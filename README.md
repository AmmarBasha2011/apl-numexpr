Last updated: 2026-12-02

# مكتبة numexpr للغة APL

تقييم التعابير العددية بسرعة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `numexpr`.

## التثبيت

```
عمار مكتبة تحميل numexpr
```

أو من داخل مشروعك:

```apl
استورد numexpr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `numexpr`، فلازم تكون متسطبة:

```
pip install numexpr
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 92، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تعابير_عددية_برينت_فيرسيونس` | `numexpr.print_versions` | دالة |
| `تعابير_عددية_تيست` | `numexpr.test` | دالة |
| `تعابير_عددية_كبوينفو_CPU_معلومات_أساس` | `numexpr.cpuinfo.CPUInfoBase` | دالة |
| `تعابير_عددية_كبوينفو_جيتاوتبوت` | `numexpr.cpuinfo.getoutput` | دالة |
| `تعابير_عددية_كبوينفو_داروين_CPU_معلومات` | `numexpr.cpuinfo.DarwinCPUInfo` | دالة |
| `تعابير_عددية_كبوينفو_سون_OSCPU_معلومات` | `numexpr.cpuinfo.SunOSCPUInfo` | دالة |
| `تعابير_عددية_كبوينفو_كوماند_حسب_سطر` | `numexpr.cpuinfo.command_by_line` | دالة |
| `تعابير_عددية_كبوينفو_كوماند_معلومات` | `numexpr.cpuinfo.command_info` | دالة |
| `تعابير_عددية_كبوينفو_لينوكس_CPU_معلومات` | `numexpr.cpuinfo.LinuxCPUInfo` | دالة |
| `تعابير_عددية_كبوينفو_مفتاح_قيمة_فروم_كوماند` | `numexpr.cpuinfo.key_value_from_command` | دالة |
| `تعابير_عددية_كبوينفو_نيت_بسدكبو_معلومات` | `numexpr.cpuinfo.NetBSDCPUInfo` | دالة |
| `تعابير_عددية_كبوينفو_وين_32_CPU_معلومات` | `numexpr.cpuinfo.Win32CPUInfo` | دالة |
| `تعابير_عددية_كبوينفو_يريكسكبو_معلومات` | `numexpr.cpuinfo.IRIXCPUInfo` | دالة |
| `تعابير_عددية_كبوينفو_يريكسكبو_معلومات_جلب_يب` | `numexpr.cpuinfo.IRIXCPUInfo.get_ip` | دالة |
| `تعابير_عددية_نيكومبيلير_AST_نود` | `numexpr.necompiler.ASTNode` | دالة |
| `تعابير_عددية_نيكومبيلير_AST_نود_بوستوردير_والك` | `numexpr.necompiler.ASTNode.postorderWalk` | دالة |
| `تعابير_عددية_نيكومبيلير_AST_نود_تيبيكود` | `numexpr.necompiler.ASTNode.typecode` | دالة |
| `تعابير_عددية_نيكومبيلير_AST_نود_كل_من` | `numexpr.necompiler.ASTNode.allOf` | دالة |
| `تعابير_عددية_نيكومبيلير_AST_نود_مفتاح` | `numexpr.necompiler.ASTNode.key` | دالة |
| `تعابير_عددية_نيكومبيلير_اسيجن_برانتش_ريجيستيرس` | `numexpr.necompiler.assignBranchRegisters` | دالة |
| `تعابير_عددية_نيكومبيلير_اسيجن_ليف_ريجيستيرس` | `numexpr.necompiler.assignLeafRegisters` | دالة |
| `تعابير_عددية_نيكومبيلير_اطوِ_دوبليكات_سوبتريس` | `numexpr.necompiler.collapseDuplicateSubtrees` | دالة |
| `تعابير_عددية_نيكومبيلير_بريكومبيل` | `numexpr.necompiler.precompile` | دالة |
| `تعابير_عددية_نيكومبيلير_جلب_ارجومينتس` | `numexpr.necompiler.getArguments` | دالة |
| `تعابير_عددية_نيكومبيلير_جلب_كونتيكست` | `numexpr.necompiler.getContext` | دالة |
| `تعابير_عددية_نيكومبيلير_جلب_كونستانتس` | `numexpr.necompiler.getConstants` | دالة |
| `تعابير_عددية_نيكومبيلير_جلب_نوع` | `numexpr.necompiler.getType` | دالة |
| `تعابير_عددية_نيكومبيلير_جلب_يكسبر_ناميس` | `numexpr.necompiler.getExprNames` | دالة |
| `تعابير_عددية_نيكومبيلير_جلب_ينبوت_وردير` | `numexpr.necompiler.getInputOrder` | دالة |
| `تعابير_عددية_نيكومبيلير_ديساسيمبل` | `numexpr.necompiler.disassemble` | دالة |
| `تعابير_عددية_نيكومبيلير_رتّب_نوديس_حسب_وردير` | `numexpr.necompiler.sortNodesByOrder` | دالة |
| `تعابير_عددية_نيكومبيلير_ري_يفالوات` | `numexpr.necompiler.re_evaluate` | دالة |
| `تعابير_عددية_نيكومبيلير_ريجيستير` | `numexpr.necompiler.Register` | دالة |
| `تعابير_عددية_نيكومبيلير_سيج_بيرمس` | `numexpr.necompiler.sigPerms` | دالة |
| `تعابير_عددية_نيكومبيلير_ضبط_ريجيستير_أرقام_فور_تيمبوراريس` | `numexpr.necompiler.setRegisterNumbersForTemporaries` | دالة |
| `تعابير_عددية_نيكومبيلير_ضبط_ورديريد_ريجيستير_أرقام` | `numexpr.necompiler.setOrderedRegisterNumbers` | دالة |
| `تعابير_عددية_نيكومبيلير_فاليدات` | `numexpr.necompiler.validate` | دالة |
| `تعابير_عددية_نيكومبيلير_كومبيل_ثري_ادر_فورم` | `numexpr.necompiler.compileThreeAddrForm` | دالة |
| `تعابير_عددية_نيكومبيلير_كونفيرت_AS_تو_ثري_ادر_فورم` | `numexpr.necompiler.convertASTtoThreeAddrForm` | دالة |
| `تعابير_عددية_نيكومبيلير_كونفيرت_كونستانت_إلى_كيند` | `numexpr.necompiler.convertConstantToKind` | دالة |
| `تعابير_عددية_نيكومبيلير_نص_إلى_يكسبريسيون` | `numexpr.necompiler.stringToExpression` | دالة |
| `تعابير_عددية_نيكومبيلير_نوع_كومبيل_است` | `numexpr.necompiler.typeCompileAst` | دالة |
| `تعابير_عددية_نيكومبيلير_نوم_يكسبر` | `numexpr.necompiler.NumExpr` | دالة |
| `تعابير_عددية_نيكومبيلير_وبتيميز_تيمبوراريس_الوكاتيون` | `numexpr.necompiler.optimizeTemporariesAllocation` | دالة |
| `تعابير_عددية_نيكومبيلير_يس_ريدوكتيون` | `numexpr.necompiler.isReduction` | دالة |
| `تعابير_عددية_نيكومبيلير_يفالوات` | `numexpr.necompiler.evaluate` | دالة |
| `تعابير_عددية_نيكومبيلير_يكسبريسيون_إلى_AST` | `numexpr.necompiler.expressionToAST` | دالة |
| `تعابير_عددية_نيكومبيلير_يميديات` | `numexpr.necompiler.Immediate` | دالة |
| `تعابير_عددية_وتيلس_جلب_فمل_فيرسيون` | `numexpr.utils.get_vml_version` | دالة |
| `تعابير_عددية_وتيلس_جلب_فمل_نوم_ثريدس` | `numexpr.utils.get_vml_num_threads` | دالة |
| `تعابير_عددية_وتيلس_جلب_نوم_ثريدس` | `numexpr.utils.get_num_threads` | دالة |
| `تعابير_عددية_وتيلس_ديتيكت_رقم_من_ثريدس` | `numexpr.utils.detect_number_of_threads` | دالة |
| `تعابير_عددية_وتيلس_ديتيكت_رقم_من_كوريس` | `numexpr.utils.detect_number_of_cores` | دالة |
| `تعابير_عددية_وتيلس_ذاكرة_مؤقتة_قاموس` | `numexpr.utils.CacheDict` | دالة |
| `تعابير_عددية_وتيلس_ضبط_فمل_اكوراسي_نمط` | `numexpr.utils.set_vml_accuracy_mode` | دالة |
| `تعابير_عددية_وتيلس_ضبط_فمل_نوم_ثريدس` | `numexpr.utils.set_vml_num_threads` | دالة |
| `تعابير_عددية_وتيلس_ضبط_نوم_ثريدس` | `numexpr.utils.set_num_threads` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس` | `numexpr.utils.ContextDict` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس_احذف` | `numexpr.utils.ContextDict.delete` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس_امسح` | `numexpr.utils.ContextDict.clear` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس_جلب` | `numexpr.utils.ContextDict.get` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس_حدّث` | `numexpr.utils.ContextDict.update` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس_ضبط` | `numexpr.utils.ContextDict.set` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس_عناصر` | `numexpr.utils.ContextDict.items` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس_قيم` | `numexpr.utils.ContextDict.values` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس_كل` | `numexpr.utils.ContextDict.all` | دالة |
| `تعابير_عددية_وتيلس_كونتيكست_قاموس_مفاتيح` | `numexpr.utils.ContextDict.keys` | دالة |
| `تعابير_عددية_يكسبريسيونس_بيست_كونستانت_نوع` | `numexpr.expressions.bestConstantType` | دالة |
| `تعابير_عددية_يكسبريسيونس_بينوب` | `numexpr.expressions.binop` | دالة |
| `تعابير_عددية_يكسبريسيونس_جلب_كيند` | `numexpr.expressions.getKind` | دالة |
| `تعابير_عددية_يكسبريسيونس_جلب_وبتيميزاتيون` | `numexpr.expressions.get_optimization` | دالة |
| `تعابير_عددية_يكسبريسيونس_جين_ريدوك_اكسيس_فونك` | `numexpr.expressions.gen_reduce_axis_func` | دالة |
| `تعابير_عددية_يكسبريسيونس_راو_نود` | `numexpr.expressions.RawNode` | دالة |
| `تعابير_عددية_يكسبريسيونس_فاريابل_نود` | `numexpr.expressions.VariableNode` | دالة |
| `تعابير_عددية_يكسبريسيونس_فونك` | `numexpr.expressions.func` | دالة |
| `تعابير_عددية_يكسبريسيونس_فونك_نود` | `numexpr.expressions.FuncNode` | دالة |
| `تعابير_عددية_يكسبريسيونس_كل_كونستانت_نوديس` | `numexpr.expressions.allConstantNodes` | دالة |
| `تعابير_عددية_يكسبريسيونس_كومون_كيند` | `numexpr.expressions.commonKind` | دالة |
| `تعابير_عددية_يكسبريسيونس_كونتيكست` | `numexpr.expressions.Context` | دالة |
| `تعابير_عددية_يكسبريسيونس_كونتيكست_جلب` | `numexpr.expressions.Context.get` | دالة |
| `تعابير_عددية_يكسبريسيونس_كونتيكست_جلب_كورينت_كونتيكست` | `numexpr.expressions.Context.get_current_context` | دالة |
| `تعابير_عددية_يكسبريسيونس_كونتيكست_ضبط_جديد_كونتيكست` | `numexpr.expressions.Context.set_new_context` | دالة |
| `تعابير_عددية_يكسبريسيونس_كونستانت_نود` | `numexpr.expressions.ConstantNode` | دالة |
| `تعابير_عددية_يكسبريسيونس_ليف_نود` | `numexpr.expressions.LeafNode` | دالة |
| `تعابير_عددية_يكسبريسيونس_وب_نود` | `numexpr.expressions.OpNode` | دالة |
| `تعابير_عددية_يكسبريسيونس_وفيلبير` | `numexpr.expressions.ophelper` | دالة |
| `تعابير_عددية_يكسبريسيونس_يس_كونستانت` | `numexpr.expressions.isConstant` | دالة |
| `تعابير_عددية_يكسبريسيونس_يكسبريسيون` | `numexpr.expressions.Expression` | دالة |
| `تعابير_عددية_يكسبريسيونس_يكسبريسيون_نود` | `numexpr.expressions.ExpressionNode` | دالة |
| `تعابير_عددية_يكسبريسيونس_يكسبريسيون_نود_جلب_ريل` | `numexpr.expressions.ExpressionNode.get_real` | دالة |
| `تعابير_عددية_يكسبريسيونس_يكسبريسيون_نود_جلب_يماج` | `numexpr.expressions.ExpressionNode.get_imag` | دالة |
| `تعابير_عددية_يكسبريسيونس_ينكود_اكسيس` | `numexpr.expressions.encode_axis` | دالة |
| `تعابير_عددية_MAX_ثريدس` | `numexpr.MAX_THREADS` | ثابت |
| `تعابير_عددية_وتيلس_MAX_ثريدس` | `numexpr.utils.MAX_THREADS` | ثابت |
| `تعابير_عددية_ينتيربريتير_MAX_ثريدس` | `numexpr.interpreter.MAX_THREADS` | ثابت |
