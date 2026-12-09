// Probe: the real `COUNT(DISTINCT ?x)` of the engine on a split column.
#include <random>

#include "../benchmark/infrastructure/Benchmark.h"
#include "../test/util/IndexTestHelpers.h"
#include "engine/sparqlExpressions/AggregateExpression.h"
#include "engine/sparqlExpressions/LiteralExpression.h"
#include "util/Log.h"

namespace ad_benchmark {
namespace {
using namespace sparqlExpression;

struct Ctx {
  QueryExecutionContext* qec = ad_utility::testing::getQec("");
  VariableToColumnMap varToCol{qec->getAllocator()};
  LocalVocab localVocab{qec->getAllocator()};
  IdTable table{ad_utility::makeUnlimitedAllocator<Id>()};
  EvaluationContext context{*qec, varToCol, table.asStaticView<0>(),
                            ad_utility::makeUnlimitedAllocator<Id>(), localVocab,
                            std::make_shared<ad_utility::CancellationHandle<>>()};
  Ctx(size_t n, uint64_t maxValue, bool sorted) {
    table.setNumColumns(1);
    table.resize(n);
    std::mt19937_64 gen{42};
    std::uniform_int_distribution<uint64_t> value(0, maxValue);
    std::vector<uint64_t> v(n);
    for (auto& x : v) x = value(gen);
    if (sorted) std::sort(v.begin(), v.end());
    auto col = table.getColumn(0);
    for (size_t i = 0; i < n; ++i)
      col[i] = Id::makeFromVocabIndex(VocabIndex::make(v[i]));
    context._inputTable = table.asStaticView<0>();
    context._beginIndex = 0;
    context._endIndex = table.size();
    varToCol[Variable{"?x"}] = makeAlwaysDefinedColumn(0);
  }
};

class CountProbe : public BenchmarkInterface {
 public:
  std::string name() const final { return "count distinct probe"; }
  BenchmarkResults runAllBenchmarks() final {
    BenchmarkResults results{};
    for (auto [label, rows, maxValue] :
         {std::tuple{"42 distinct sorted, 50M rows", size_t{50'000'000}, uint64_t{41}},
          std::tuple{"all distinct sorted, 10M rows", size_t{10'000'000},
                     uint64_t{1} << 40}}) {
      Ctx ctx(rows, maxValue, true);
      auto& g = results.addGroup(label);
      for (bool distinct : {true, false}) {
        g.addMeasurement(distinct ? "COUNT DISTINCT" : "COUNT", [&ctx, distinct] {
          CountExpression e{distinct, std::make_unique<VariableExpression>(Variable{"?x"})};
          auto r = e.evaluate(&ctx.context);
          AD_LOG_INFO << std::get<Id>(r) << std::endl;
        });
      }
    }
    return results;
  }
};
}  // namespace
AD_REGISTER_BENCHMARK(CountProbe);
}  // namespace ad_benchmark
