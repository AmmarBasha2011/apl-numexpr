"""مولّد تلقائياً — مكتبة numexpr لـ APL.

تقييم التعابير العددية بسرعة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية numexpr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUMEXPR_FUNCS = {
    "تعابير_عددية_برينت_فيرسيونس": "numexpr.print_versions",
    "تعابير_عددية_تيست": "numexpr.test",
    "تعابير_عددية_كبوينفو_CPU_معلومات_أساس": "numexpr.cpuinfo.CPUInfoBase",
    "تعابير_عددية_كبوينفو_جيتاوتبوت": "numexpr.cpuinfo.getoutput",
    "تعابير_عددية_كبوينفو_داروين_CPU_معلومات": "numexpr.cpuinfo.DarwinCPUInfo",
    "تعابير_عددية_كبوينفو_سون_OSCPU_معلومات": "numexpr.cpuinfo.SunOSCPUInfo",
    "تعابير_عددية_كبوينفو_كوماند_حسب_سطر": "numexpr.cpuinfo.command_by_line",
    "تعابير_عددية_كبوينفو_كوماند_معلومات": "numexpr.cpuinfo.command_info",
    "تعابير_عددية_كبوينفو_لينوكس_CPU_معلومات": "numexpr.cpuinfo.LinuxCPUInfo",
    "تعابير_عددية_كبوينفو_مفتاح_قيمة_فروم_كوماند": "numexpr.cpuinfo.key_value_from_command",
    "تعابير_عددية_كبوينفو_نيت_بسدكبو_معلومات": "numexpr.cpuinfo.NetBSDCPUInfo",
    "تعابير_عددية_كبوينفو_وين_32_CPU_معلومات": "numexpr.cpuinfo.Win32CPUInfo",
    "تعابير_عددية_كبوينفو_يريكسكبو_معلومات": "numexpr.cpuinfo.IRIXCPUInfo",
    "تعابير_عددية_كبوينفو_يريكسكبو_معلومات_جلب_يب": "numexpr.cpuinfo.IRIXCPUInfo.get_ip",
    "تعابير_عددية_نيكومبيلير_AST_نود": "numexpr.necompiler.ASTNode",
    "تعابير_عددية_نيكومبيلير_AST_نود_بوستوردير_والك": "numexpr.necompiler.ASTNode.postorderWalk",
    "تعابير_عددية_نيكومبيلير_AST_نود_تيبيكود": "numexpr.necompiler.ASTNode.typecode",
    "تعابير_عددية_نيكومبيلير_AST_نود_كل_من": "numexpr.necompiler.ASTNode.allOf",
    "تعابير_عددية_نيكومبيلير_AST_نود_مفتاح": "numexpr.necompiler.ASTNode.key",
    "تعابير_عددية_نيكومبيلير_اسيجن_برانتش_ريجيستيرس": "numexpr.necompiler.assignBranchRegisters",
    "تعابير_عددية_نيكومبيلير_اسيجن_ليف_ريجيستيرس": "numexpr.necompiler.assignLeafRegisters",
    "تعابير_عددية_نيكومبيلير_اطوِ_دوبليكات_سوبتريس": "numexpr.necompiler.collapseDuplicateSubtrees",
    "تعابير_عددية_نيكومبيلير_بريكومبيل": "numexpr.necompiler.precompile",
    "تعابير_عددية_نيكومبيلير_جلب_ارجومينتس": "numexpr.necompiler.getArguments",
    "تعابير_عددية_نيكومبيلير_جلب_كونتيكست": "numexpr.necompiler.getContext",
    "تعابير_عددية_نيكومبيلير_جلب_كونستانتس": "numexpr.necompiler.getConstants",
    "تعابير_عددية_نيكومبيلير_جلب_نوع": "numexpr.necompiler.getType",
    "تعابير_عددية_نيكومبيلير_جلب_يكسبر_ناميس": "numexpr.necompiler.getExprNames",
    "تعابير_عددية_نيكومبيلير_جلب_ينبوت_وردير": "numexpr.necompiler.getInputOrder",
    "تعابير_عددية_نيكومبيلير_ديساسيمبل": "numexpr.necompiler.disassemble",
    "تعابير_عددية_نيكومبيلير_رتّب_نوديس_حسب_وردير": "numexpr.necompiler.sortNodesByOrder",
    "تعابير_عددية_نيكومبيلير_ري_يفالوات": "numexpr.necompiler.re_evaluate",
    "تعابير_عددية_نيكومبيلير_ريجيستير": "numexpr.necompiler.Register",
    "تعابير_عددية_نيكومبيلير_سيج_بيرمس": "numexpr.necompiler.sigPerms",
    "تعابير_عددية_نيكومبيلير_ضبط_ريجيستير_أرقام_فور_تيمبوراريس": "numexpr.necompiler.setRegisterNumbersForTemporaries",
    "تعابير_عددية_نيكومبيلير_ضبط_ورديريد_ريجيستير_أرقام": "numexpr.necompiler.setOrderedRegisterNumbers",
    "تعابير_عددية_نيكومبيلير_فاليدات": "numexpr.necompiler.validate",
    "تعابير_عددية_نيكومبيلير_كومبيل_ثري_ادر_فورم": "numexpr.necompiler.compileThreeAddrForm",
    "تعابير_عددية_نيكومبيلير_كونفيرت_AS_تو_ثري_ادر_فورم": "numexpr.necompiler.convertASTtoThreeAddrForm",
    "تعابير_عددية_نيكومبيلير_كونفيرت_كونستانت_إلى_كيند": "numexpr.necompiler.convertConstantToKind",
    "تعابير_عددية_نيكومبيلير_نص_إلى_يكسبريسيون": "numexpr.necompiler.stringToExpression",
    "تعابير_عددية_نيكومبيلير_نوع_كومبيل_است": "numexpr.necompiler.typeCompileAst",
    "تعابير_عددية_نيكومبيلير_نوم_يكسبر": "numexpr.necompiler.NumExpr",
    "تعابير_عددية_نيكومبيلير_وبتيميز_تيمبوراريس_الوكاتيون": "numexpr.necompiler.optimizeTemporariesAllocation",
    "تعابير_عددية_نيكومبيلير_يس_ريدوكتيون": "numexpr.necompiler.isReduction",
    "تعابير_عددية_نيكومبيلير_يفالوات": "numexpr.necompiler.evaluate",
    "تعابير_عددية_نيكومبيلير_يكسبريسيون_إلى_AST": "numexpr.necompiler.expressionToAST",
    "تعابير_عددية_نيكومبيلير_يميديات": "numexpr.necompiler.Immediate",
    "تعابير_عددية_وتيلس_جلب_فمل_فيرسيون": "numexpr.utils.get_vml_version",
    "تعابير_عددية_وتيلس_جلب_فمل_نوم_ثريدس": "numexpr.utils.get_vml_num_threads",
    "تعابير_عددية_وتيلس_جلب_نوم_ثريدس": "numexpr.utils.get_num_threads",
    "تعابير_عددية_وتيلس_ديتيكت_رقم_من_ثريدس": "numexpr.utils.detect_number_of_threads",
    "تعابير_عددية_وتيلس_ديتيكت_رقم_من_كوريس": "numexpr.utils.detect_number_of_cores",
    "تعابير_عددية_وتيلس_ذاكرة_مؤقتة_قاموس": "numexpr.utils.CacheDict",
    "تعابير_عددية_وتيلس_ضبط_فمل_اكوراسي_نمط": "numexpr.utils.set_vml_accuracy_mode",
    "تعابير_عددية_وتيلس_ضبط_فمل_نوم_ثريدس": "numexpr.utils.set_vml_num_threads",
    "تعابير_عددية_وتيلس_ضبط_نوم_ثريدس": "numexpr.utils.set_num_threads",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس": "numexpr.utils.ContextDict",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس_احذف": "numexpr.utils.ContextDict.delete",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس_امسح": "numexpr.utils.ContextDict.clear",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس_جلب": "numexpr.utils.ContextDict.get",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس_حدّث": "numexpr.utils.ContextDict.update",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس_ضبط": "numexpr.utils.ContextDict.set",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس_عناصر": "numexpr.utils.ContextDict.items",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس_قيم": "numexpr.utils.ContextDict.values",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس_كل": "numexpr.utils.ContextDict.all",
    "تعابير_عددية_وتيلس_كونتيكست_قاموس_مفاتيح": "numexpr.utils.ContextDict.keys",
    "تعابير_عددية_يكسبريسيونس_بيست_كونستانت_نوع": "numexpr.expressions.bestConstantType",
    "تعابير_عددية_يكسبريسيونس_بينوب": "numexpr.expressions.binop",
    "تعابير_عددية_يكسبريسيونس_جلب_كيند": "numexpr.expressions.getKind",
    "تعابير_عددية_يكسبريسيونس_جلب_وبتيميزاتيون": "numexpr.expressions.get_optimization",
    "تعابير_عددية_يكسبريسيونس_جين_ريدوك_اكسيس_فونك": "numexpr.expressions.gen_reduce_axis_func",
    "تعابير_عددية_يكسبريسيونس_راو_نود": "numexpr.expressions.RawNode",
    "تعابير_عددية_يكسبريسيونس_فاريابل_نود": "numexpr.expressions.VariableNode",
    "تعابير_عددية_يكسبريسيونس_فونك": "numexpr.expressions.func",
    "تعابير_عددية_يكسبريسيونس_فونك_نود": "numexpr.expressions.FuncNode",
    "تعابير_عددية_يكسبريسيونس_كل_كونستانت_نوديس": "numexpr.expressions.allConstantNodes",
    "تعابير_عددية_يكسبريسيونس_كومون_كيند": "numexpr.expressions.commonKind",
    "تعابير_عددية_يكسبريسيونس_كونتيكست": "numexpr.expressions.Context",
    "تعابير_عددية_يكسبريسيونس_كونتيكست_جلب": "numexpr.expressions.Context.get",
    "تعابير_عددية_يكسبريسيونس_كونتيكست_جلب_كورينت_كونتيكست": "numexpr.expressions.Context.get_current_context",
    "تعابير_عددية_يكسبريسيونس_كونتيكست_ضبط_جديد_كونتيكست": "numexpr.expressions.Context.set_new_context",
    "تعابير_عددية_يكسبريسيونس_كونستانت_نود": "numexpr.expressions.ConstantNode",
    "تعابير_عددية_يكسبريسيونس_ليف_نود": "numexpr.expressions.LeafNode",
    "تعابير_عددية_يكسبريسيونس_وب_نود": "numexpr.expressions.OpNode",
    "تعابير_عددية_يكسبريسيونس_وفيلبير": "numexpr.expressions.ophelper",
    "تعابير_عددية_يكسبريسيونس_يس_كونستانت": "numexpr.expressions.isConstant",
    "تعابير_عددية_يكسبريسيونس_يكسبريسيون": "numexpr.expressions.Expression",
    "تعابير_عددية_يكسبريسيونس_يكسبريسيون_نود": "numexpr.expressions.ExpressionNode",
    "تعابير_عددية_يكسبريسيونس_يكسبريسيون_نود_جلب_ريل": "numexpr.expressions.ExpressionNode.get_real",
    "تعابير_عددية_يكسبريسيونس_يكسبريسيون_نود_جلب_يماج": "numexpr.expressions.ExpressionNode.get_imag",
    "تعابير_عددية_يكسبريسيونس_ينكود_اكسيس": "numexpr.expressions.encode_axis",
}

NUMEXPR_CONSTS = {
    "تعابير_عددية_MAX_ثريدس": "numexpr.MAX_THREADS",
    "تعابير_عددية_وتيلس_MAX_ثريدس": "numexpr.utils.MAX_THREADS",
    "تعابير_عددية_ينتيربريتير_MAX_ثريدس": "numexpr.interpreter.MAX_THREADS",
}

IMPORT_MODULES = ['numexpr', 'numexpr.cpuinfo', 'numexpr.expressions', 'numexpr.interpreter', 'numexpr.necompiler', 'numexpr.utils']
IMPORT_CHECK = r"(?<![\w.])(?:numexpr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUMEXPR_HELP = [
    "# numexpr - تقييم التعابير العددية بسرعة",
]

_NUMEXPR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _numexpr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUMEXPR_CONSTS:
        return NUMEXPR_CONSTS[word]
    if word in NUMEXPR_FUNCS:
        return NUMEXPR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUMEXPR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUMEXPR_TOKEN.sub(_numexpr_replace, text)
