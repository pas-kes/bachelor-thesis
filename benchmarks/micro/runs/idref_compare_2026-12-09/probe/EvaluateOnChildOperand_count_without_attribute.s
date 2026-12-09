0: stp x29, x30, [sp, #-96]!
4: adrp x2, 0
4: R_AARCH64_ADR_GOT_PAGE __stack_chk_guard
8: ldr x2, [x2]
8: R_AARCH64_LD64_GOT_LO12_NC __stack_chk_guard
c: mov x29, sp
10: stp x19, x20, [sp, #16]
14: mov x20, x0
18: mov x0, x1
1c: stp x21, x22, [sp, #32]
20: stp x23, x24, [sp, #48]
24: stp x25, x26, [sp, #64]
28: str x27, [sp, #80]
2c: sub sp, sp, #0x210
30: mov x27, x1
34: add x24, sp, #0x28
38: ldr x1, [x2]
3c: str x1, [sp, #520]
40: mov x1, #0x0
44: mov x8, x24
48: add x21, x27, #0x70
4c: bl 0
4c: CALL ad_utility::ForceInputView<ranges::filter_view<std::ranges::transform_view<columnBasedIdTa
50: ldrb w0, [x27, #136]
54: tbnz w0, #0, 8c
58: ldr q0, [x27]
5c: add x19, sp, #0x10
60: mov x1, x19
64: mov x0, x27
68: str x27, [sp, #32]
6c: str q0, [sp, #16]
70: bl 0
70: CALL ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicI
74: mov w0, #0x1
78: ldp x2, x3, [sp, #16]
7c: stp x2, x3, [x27, #112]
80: ldr x1, [sp, #32]
84: str x1, [x21, #16]
88: strb w0, [x21, #24]
8c: ldr x1, [x27]
90: adrp x26, 0
90: R_AARCH64_ADR_PREL_PG_HI21 .data.rel.local+0x1100
94: ldr x0, [x27, #16]
98: add x25, x26, #0x0
98: R_AARCH64_ADD_ABS_LO12_NC .data.rel.local+0x1100
9c: ldr x19, [sp, #40]
a0: add x3, x25, #0x5e0
a4: add x0, x1, x0, lsl #3
a8: adrp x2, 0
a8: R_AARCH64_ADR_PREL_PG_HI21 .rodata._ZZNK16sparqlExpression6detail22EvaluateOnChildOperandINS0_9OperationILm2ENS0_23FunctionAndValueGettersINS0_29NumericExpressionForAggregateISt4plusIvEEEJNS0_18NumericValueGetterEEEEJEEENS0_17AvgFinalOperationEEclISt7variantIJN18columnBasedIdTable11splitLayout13SplitLayoutIdE15LocalVocabEntryEEEESE_IJSJ_SH_N10ad_utility21VectorWithMemoryLimitISJ_EENSL_ISH_EENSK_14SetOfIntervalsE8VariableEERKSA_SH_RKSB_PNS_17EvaluationContextEbOT_ENKUlSY_E_clIN7cppcoro9generatorIKSJ_NS11_9NoDetailsEEEEEDaSY_.str1.8
ac: cmp x19, x0
b0: add x2, x2, #0x0
b0: R_AARCH64_ADD_ABS_LO12_NC .rodata._ZZNK16sparqlExpression6detail22EvaluateOnChildOperandINS0_9OperationILm2ENS0_23FunctionAndValueGettersINS0_29NumericExpressionForAggregateISt4plusIvEEEJNS0_18NumericValueGetterEEEEJEEENS0_17AvgFinalOperationEEclISt7variantIJN18columnBasedIdTable11splitLayout13SplitLayoutIdE15LocalVocabEntryEEEESE_IJSJ_SH_N10ad_utility21VectorWithMemoryLimitISJ_EENSL_ISH_EENSK_14SetOfIntervalsE8VariableEERKSA_SH_RKSB_PNS_17EvaluationContextEbOT_ENKUlSY_E_clIN7cppcoro9generatorIKSJ_NS11_9NoDetailsEEEEEDaSY_.str1.8
b4: cset w0, ne
b8: mov x1, #0x12
bc: bl 0
bc: CALL void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::
c0: ldr x23, [sp, #48]
c4: add x0, sp, #0x210
c8: add x2, sp, #0x210
cc: ldr x1, [x19], #8
d0: stur wzr, [x0, #-15]
d4: ldrb w0, [x23], #1
d8: str x1, [sp, #504]
dc: strb w0, [sp, #512]
e0: sturh wzr, [x2, #-11]
e4: strb wzr, [sp, #519]
e8: str x1, [sp, #168]
ec: ldp x4, x5, [x2, #-24]
f0: stp x4, x5, [x2, #-40]
f4: strb w0, [sp, #496]
f8: add x0, sp, #0x210
fc: str x1, [sp, #200]
100: ldr x2, [sp, #496]
104: stp x4, x5, [x0, #-56]
108: str x2, [sp, #176]
10c: str x2, [sp, #208]
110: str x1, [sp, #216]
114: str x2, [sp, #224]
118: str x1, [sp, #232]
11c: str x2, [sp, #240]
120: str x1, [sp, #248]
124: str x2, [sp, #256]
128: str x1, [sp, #264]
12c: str x2, [sp, #272]
130: str x1, [sp, #280]
134: str x2, [sp, #288]
138: str x1, [sp, #296]
13c: str x2, [sp, #304]
140: str x1, [sp, #488]
144: stp x1, x2, [sp, #504]
148: ldp x0, x3, [x20]
14c: stp x1, x2, [sp, #72]
150: stp x1, x2, [sp, #88]
154: stp x1, x2, [sp, #104]
158: stp x1, x2, [sp, #152]
15c: stp x1, x2, [sp, #184]
160: bl 0
160: CALL sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::
164: and x22, x0, #0xff
168: ldr x0, [x20, #32]
16c: add x1, x25, #0x5f8
170: mov w25, #0x1
174: bl 0
174: CALL sparqlExpression::detail::EvaluateOnChildOperand<sparqlExpression::detail::Operation<2ul, 
178: stp x19, x23, [sp, #40]
17c: mov x1, x24
180: ldr x0, [sp, #64]
184: add x23, sp, #0x10
188: bl 0
188: CALL ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicI
18c: b 260
190: ldr x0, [sp, #48]
194: add x1, sp, #0x210
198: add x2, sp, #0x210
19c: ldrb w0, [x0]
1a0: stur wzr, [x1, #-31]
1a4: ldr x1, [x19]
1a8: str x1, [sp, #488]
1ac: strb w0, [sp, #496]
1b0: sturh wzr, [x2, #-27]
1b4: strb wzr, [sp, #503]
1b8: str x1, [sp, #328]
1bc: ldp x4, x5, [x2, #-40]
1c0: stp x4, x5, [x2, #-56]
1c4: strb w0, [sp, #480]
1c8: add x0, sp, #0x210
1cc: str x1, [sp, #360]
1d0: ldr x2, [sp, #480]
1d4: stp x4, x5, [x0, #-136]
1d8: str x2, [sp, #336]
1dc: str x2, [sp, #368]
1e0: str x1, [sp, #376]
1e4: str x2, [sp, #384]
1e8: str x1, [sp, #408]
1ec: str x2, [sp, #416]
1f0: str x1, [sp, #424]
1f4: str x2, [sp, #432]
1f8: str x1, [sp, #440]
1fc: str x2, [sp, #448]
200: str x1, [sp, #456]
204: stp x2, x1, [sp, #464]
208: stp x1, x2, [sp, #488]
20c: str x1, [sp, #504]
210: str x2, [sp, #512]
214: ldp x0, x3, [x20]
218: stp x1, x2, [sp, #120]
21c: stp x1, x2, [sp, #136]
220: stp x1, x2, [sp, #312]
224: stp x1, x2, [sp, #344]
228: bl 0
228: CALL sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::
22c: add x22, x22, w0, uxtb
230: ldr x1, [x20, #32]
234: ldr x0, [x1]
238: ldr x0, [x0, #520]
23c: ldr w1, [x0]
240: cbnz w1, 2fc
244: ldr x2, [sp, #48]
248: add x19, x19, #0x8
24c: ldr x0, [sp, #64]
250: add x2, x2, #0x1
254: mov x1, x24
258: stp x19, x2, [sp, #40]
25c: bl 0
25c: CALL ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicI
260: ldrb w0, [x21, #24]
264: tbnz w0, #0, 294
268: ldr q0, [x27]
26c: mov x1, x23
270: mov x0, x27
274: str x27, [sp, #32]
278: str q0, [sp, #16]
27c: bl 0
27c: CALL ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicI
280: ldp x0, x1, [x23]
284: stp x0, x1, [x21]
288: ldr x0, [x23, #16]
28c: str x0, [x21, #16]
290: strb w25, [x21, #24]
294: ldr x1, [x27]
298: ldr x0, [x27, #16]
29c: ldr x19, [sp, #40]
2a0: add x0, x1, x0, lsl #3
2a4: cmp x19, x0
2a8: b.ne 190
2ac: ldr x0, [x20, #32]
2b0: add x1, x26, #0x0
2b0: R_AARCH64_ADD_ABS_LO12_NC .data.rel.local+0x1100
2b4: add x1, x1, #0x5f8
2b8: bl 0
2b8: CALL sparqlExpression::detail::EvaluateOnChildOperand<sparqlExpression::detail::Operation<2ul, 
2bc: adrp x0, 0
2bc: R_AARCH64_ADR_GOT_PAGE __stack_chk_guard
2c0: ldr x0, [x0]
2c0: R_AARCH64_LD64_GOT_LO12_NC __stack_chk_guard
2c4: ldr x2, [sp, #520]
2c8: ldr x1, [x0]
2cc: subs x2, x2, x1
2d0: mov x1, #0x0
2d4: b.ne 340
2d8: add sp, sp, #0x210
2dc: mov x0, x22
2e0: ldp x19, x20, [sp, #16]
2e4: ldp x21, x22, [sp, #32]
2e8: ldp x23, x24, [sp, #48]
2ec: ldp x25, x26, [sp, #64]
2f0: ldr x27, [sp, #80]
2f4: ldp x29, x30, [sp], #96
2f8: ret
2fc: cmp w1, #0x2
300: b.gt 30c
304: bl 0
304: CALL .text+0xf20
308: b 244
30c: mov x0, #0x30
310: str w1, [sp, #12]
314: bl 0
314: CALL __cxa_allocate_exception
318: mov x19, x0
31c: ldr w1, [sp, #12]
320: bl 0
320: CALL ad_utility::CancellationException::CancellationException(ad_utility::CancellationState)
324: adrp x0, 0
324: R_AARCH64_ADR_GOT_PAGE __stack_chk_guard
328: ldr x0, [x0]
328: R_AARCH64_LD64_GOT_LO12_NC __stack_chk_guard
32c: ldr x2, [sp, #520]
330: ldr x1, [x0]
334: subs x2, x2, x1
338: mov x1, #0x0
33c: b.eq 378
340: bl 0
340: CALL __stack_chk_fail
344: mov x1, x0
348: mov x0, x19
34c: mov x19, x1
350: bl 0
350: CALL __cxa_free_exception
354: adrp x0, 0
354: R_AARCH64_ADR_GOT_PAGE __stack_chk_guard
358: ldr x0, [x0]
358: R_AARCH64_LD64_GOT_LO12_NC __stack_chk_guard
35c: ldr x2, [sp, #520]
360: ldr x1, [x0]
364: subs x2, x2, x1
368: mov x1, #0x0
36c: b.ne 340
370: mov x0, x19
374: bl 0
374: CALL _Unwind_Resume
378: adrp x2, 0
378: R_AARCH64_ADR_PREL_PG_HI21 ad_utility::CancellationException::~CancellationException()
37c: adrp x1, 0
37c: R_AARCH64_ADR_PREL_PG_HI21 typeinfo for ad_utility::CancellationException
380: mov x0, x19
384: add x2, x2, #0x0
384: R_AARCH64_ADD_ABS_LO12_NC ad_utility::CancellationException::~CancellationException()
388: add x1, x1, #0x0
388: R_AARCH64_ADD_ABS_LO12_NC typeinfo for ad_utility::CancellationException
38c: bl 0
38c: CALL __cxa_throw
