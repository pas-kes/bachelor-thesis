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
d0: stur wzr, [x0, #-31]
d4: ldrb w0, [x23], #1
d8: str x1, [sp, #488]
dc: strb w0, [sp, #496]
e0: sturh wzr, [x2, #-27]
e4: strb wzr, [sp, #503]
e8: str x1, [sp, #168]
ec: ldp x4, x5, [x2, #-40]
f0: stp x4, x5, [x2, #-24]
f4: strb w0, [sp, #512]
f8: add x0, sp, #0x210
fc: str x1, [sp, #200]
100: ldr x2, [sp, #512]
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
140: stp x1, x2, [sp, #488]
144: str x1, [sp, #504]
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
18c: b 24c
190: ldr x0, [sp, #48]
194: add x1, sp, #0x210
198: add x3, sp, #0x210
19c: add x6, sp, #0x210
1a0: ldrb w2, [x0]
1a4: add x0, sp, #0x210
1a8: stur wzr, [x1, #-63]
1ac: ldr x1, [x19]
1b0: str x1, [sp, #456]
1b4: strb w2, [sp, #464]
1b8: sturh wzr, [x0, #-59]
1bc: strb wzr, [sp, #471]
1c0: ldp x4, x5, [x3, #-72]
1c4: stp x4, x5, [x3, #-56]
1c8: str x1, [sp, #472]
1cc: strb w2, [sp, #480]
1d0: ldp x0, x3, [x20]
1d4: stp x4, x5, [x6, #-136]
1d8: ldp x4, x5, [x6, #-56]
1dc: stp x4, x5, [x6, #-72]
1e0: ldr x2, [sp, #480]
1e4: stp x4, x5, [x6, #-40]
1e8: stp x4, x5, [x6, #-24]
1ec: stp x4, x5, [x6, #-216]
1f0: stp x4, x5, [x6, #-200]
1f4: stp x4, x5, [x6, #-184]
1f8: stp x4, x5, [x6, #-168]
1fc: stp x4, x5, [x6, #-152]
200: stp x4, x5, [x6, #-120]
204: stp x4, x5, [x6, #-104]
208: stp x4, x5, [x6, #-88]
20c: stp x4, x5, [sp, #120]
210: stp x4, x5, [sp, #136]
214: bl 0
214: CALL sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::
218: add x22, x22, w0, uxtb
21c: ldr x1, [x20, #32]
220: ldr x0, [x1]
224: ldr x0, [x0, #520]
228: ldr w1, [x0]
22c: cbnz w1, 2e8
230: ldr x2, [sp, #48]
234: add x19, x19, #0x8
238: ldr x0, [sp, #64]
23c: add x2, x2, #0x1
240: mov x1, x24
244: stp x19, x2, [sp, #40]
248: bl 0
248: CALL ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicI
24c: ldrb w0, [x21, #24]
250: tbnz w0, #0, 280
254: ldr q0, [x27]
258: mov x1, x23
25c: mov x0, x27
260: str x27, [sp, #32]
264: str q0, [sp, #16]
268: bl 0
268: CALL ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicI
26c: ldp x0, x1, [x23]
270: stp x0, x1, [x21]
274: ldr x0, [x23, #16]
278: str x0, [x21, #16]
27c: strb w25, [x21, #24]
280: ldr x1, [x27]
284: ldr x0, [x27, #16]
288: ldr x19, [sp, #40]
28c: add x0, x1, x0, lsl #3
290: cmp x19, x0
294: b.ne 190
298: ldr x0, [x20, #32]
29c: add x1, x26, #0x0
29c: R_AARCH64_ADD_ABS_LO12_NC .data.rel.local+0x1100
2a0: add x1, x1, #0x5f8
2a4: bl 0
2a4: CALL sparqlExpression::detail::EvaluateOnChildOperand<sparqlExpression::detail::Operation<2ul, 
2a8: adrp x0, 0
2a8: R_AARCH64_ADR_GOT_PAGE __stack_chk_guard
2ac: ldr x0, [x0]
2ac: R_AARCH64_LD64_GOT_LO12_NC __stack_chk_guard
2b0: ldr x2, [sp, #520]
2b4: ldr x1, [x0]
2b8: subs x2, x2, x1
2bc: mov x1, #0x0
2c0: b.ne 32c
2c4: add sp, sp, #0x210
2c8: mov x0, x22
2cc: ldp x19, x20, [sp, #16]
2d0: ldp x21, x22, [sp, #32]
2d4: ldp x23, x24, [sp, #48]
2d8: ldp x25, x26, [sp, #64]
2dc: ldr x27, [sp, #80]
2e0: ldp x29, x30, [sp], #96
2e4: ret
2e8: cmp w1, #0x2
2ec: b.gt 2f8
2f0: bl 0
2f0: CALL .text+0xf20
2f4: b 230
2f8: mov x0, #0x30
2fc: str w1, [sp, #12]
300: bl 0
300: CALL __cxa_allocate_exception
304: mov x19, x0
308: ldr w1, [sp, #12]
30c: bl 0
30c: CALL ad_utility::CancellationException::CancellationException(ad_utility::CancellationState)
310: adrp x0, 0
310: R_AARCH64_ADR_GOT_PAGE __stack_chk_guard
314: ldr x0, [x0]
314: R_AARCH64_LD64_GOT_LO12_NC __stack_chk_guard
318: ldr x2, [sp, #520]
31c: ldr x1, [x0]
320: subs x2, x2, x1
324: mov x1, #0x0
328: b.eq 364
32c: bl 0
32c: CALL __stack_chk_fail
330: mov x1, x0
334: mov x0, x19
338: mov x19, x1
33c: bl 0
33c: CALL __cxa_free_exception
340: adrp x0, 0
340: R_AARCH64_ADR_GOT_PAGE __stack_chk_guard
344: ldr x0, [x0]
344: R_AARCH64_LD64_GOT_LO12_NC __stack_chk_guard
348: ldr x2, [sp, #520]
34c: ldr x1, [x0]
350: subs x2, x2, x1
354: mov x1, #0x0
358: b.ne 32c
35c: mov x0, x19
360: bl 0
360: CALL _Unwind_Resume
364: adrp x2, 0
364: R_AARCH64_ADR_PREL_PG_HI21 ad_utility::CancellationException::~CancellationException()
368: adrp x1, 0
368: R_AARCH64_ADR_PREL_PG_HI21 typeinfo for ad_utility::CancellationException
36c: mov x0, x19
370: add x2, x2, #0x0
370: R_AARCH64_ADD_ABS_LO12_NC ad_utility::CancellationException::~CancellationException()
374: add x1, x1, #0x0
374: R_AARCH64_ADD_ABS_LO12_NC typeinfo for ad_utility::CancellationException
378: bl 0
378: CALL __cxa_throw
