"""مولّد تلقائياً — مكتبة dominate لـ APL.

مكتبة dominate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dominate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOMINATE_FUNCS = {
    "دومينات_تاجس_أساس": "dominate.tags.base",
    "دومينات_تاجس_ا": "dominate.tags.a",
    "دومينات_تاجس_ابر": "dominate.tags.abbr",
    "دومينات_تاجس_ادريس": "dominate.tags.address",
    "دومينات_تاجس_ارتيكل": "dominate.tags.article",
    "دومينات_تاجس_اري": "dominate.tags.area",
    "دومينات_تاجس_اسيد": "dominate.tags.aside",
    "دومينات_تاجس_اوتبوت": "dominate.tags.output",
    "دومينات_تاجس_اوديو": "dominate.tags.audio",
    "دومينات_تاجس_ب": "dominate.tags.b",
    "دومينات_تاجس_ب_2": "dominate.tags.p",
    "دومينات_تاجس_بارام": "dominate.tags.param",
    "دومينات_تاجس_بدو": "dominate.tags.bdo",
    "دومينات_تاجس_بدي": "dominate.tags.bdi",
    "دومينات_تاجس_بر": "dominate.tags.br",
    "دومينات_تاجس_بر_2": "dominate.tags.pre",
    "دومينات_تاجس_بروجريس": "dominate.tags.progress",
    "دومينات_تاجس_بلوكوت": "dominate.tags.blockquote",
    "دومينات_تاجس_بوتون": "dominate.tags.button",
    "دومينات_تاجس_بودي": "dominate.tags.body",
    "دومينات_تاجس_تابل": "dominate.tags.table",
    "دومينات_تاجس_تبودي": "dominate.tags.tbody",
    "دومينات_تاجس_تد": "dominate.tags.td",
    "دومينات_تاجس_تر": "dominate.tags.tr",
    "دومينات_تاجس_تراك": "dominate.tags.track",
    "دومينات_تاجس_تفوت": "dominate.tags.tfoot",
    "دومينات_تاجس_تيتل": "dominate.tags.title",
    "دومينات_تاجس_تيكستاري": "dominate.tags.textarea",
    "دومينات_تاجس_ث": "dominate.tags.th",
    "دومينات_تاجس_ثيد": "dominate.tags.thead",
    "دومينات_تاجس_خيار": "dominate.tags.option",
    "دومينات_تاجس_د": "dominate.tags.dd",
    "دومينات_تاجس_داتاليست": "dominate.tags.datalist",
    "دومينات_تاجس_دت": "dominate.tags.dt",
    "دومينات_تاجس_دفن": "dominate.tags.dfn",
    "دومينات_تاجس_دل": "dominate.tags.dl",
    "دومينات_تاجس_ديتيلس": "dominate.tags.details",
    "دومينات_تاجس_ديف": "dominate.tags.div",
    "دومينات_تاجس_ديل": "dominate.tags.del_",
    "دومينات_تاجس_رأس": "dominate.tags.head",
    "دومينات_تاجس_رب": "dominate.tags.rp",
    "دومينات_تاجس_رت": "dominate.tags.rt",
    "دومينات_تاجس_روبي": "dominate.tags.ruby",
    "دومينات_تاجس_س": "dominate.tags.s",
    "دومينات_تاجس_سامب": "dominate.tags.samp",
    "دومينات_تاجس_ساورك": "dominate.tags.source",
    "دومينات_تاجس_سبان": "dominate.tags.span",
    "دومينات_تاجس_سترونج": "dominate.tags.strong",
    "دومينات_تاجس_ستيل": "dominate.tags.style",
    "دومينات_تاجس_سكريبت": "dominate.tags.script",
    "دومينات_تاجس_سمال": "dominate.tags.small",
    "دومينات_تاجس_سوب": "dominate.tags.sub",
    "دومينات_تاجس_سوب_2": "dominate.tags.sup",
    "دومينات_تاجس_سوماري": "dominate.tags.summary",
    "دومينات_تاجس_سيت": "dominate.tags.cite",
    "دومينات_تاجس_سيكتيون": "dominate.tags.section",
    "دومينات_تاجس_سيليكت": "dominate.tags.select",
    "دومينات_تاجس_طبّق": "dominate.tags.map_",
    "دومينات_تاجس_فار": "dominate.tags.var",
    "دومينات_تاجس_فوتير": "dominate.tags.footer",
    "دومينات_تاجس_فورم": "dominate.tags.form",
    "دومينات_تاجس_فونت": "dominate.tags.font",
    "دومينات_تاجس_فيجكابتيون": "dominate.tags.figcaption",
    "دومينات_تاجس_فيجور": "dominate.tags.figure",
    "دومينات_تاجس_فيديو": "dominate.tags.video",
    "دومينات_تاجس_فيلدسيت": "dominate.tags.fieldset",
    "دومينات_تاجس_ق": "dominate.tags.q",
    "دومينات_تاجس_كابتيون": "dominate.tags.caption",
    "دومينات_تاجس_كانفاس": "dominate.tags.canvas",
    "دومينات_تاجس_كبد": "dominate.tags.kbd",
    "دومينات_تاجس_كود": "dominate.tags.code",
    "دومينات_تاجس_كول": "dominate.tags.col",
    "دومينات_تاجس_كولجراوب": "dominate.tags.colgroup",
    "دومينات_تاجس_كوماند": "dominate.tags.command",
    "دومينات_تاجس_كومينت": "dominate.tags.comment",
    "دومينات_تاجس_كيجين": "dominate.tags.keygen",
    "دومينات_تاجس_لابيل": "dominate.tags.label",
    "دومينات_تاجس_لي": "dominate.tags.li",
    "دومينات_تاجس_ليجيند": "dominate.tags.legend",
    "دومينات_تاجس_لينك": "dominate.tags.link",
    "دومينات_تاجس_مارك": "dominate.tags.mark",
    "دومينات_تاجس_ميتا": "dominate.tags.meta",
    "دومينات_تاجس_ميتير": "dominate.tags.meter",
    "دومينات_تاجس_مين": "dominate.tags.main",
    "دومينات_تاجس_مينو": "dominate.tags.menu",
    "دومينات_تاجس_ناف": "dominate.tags.nav",
    "دومينات_تاجس_نوسكريبت": "dominate.tags.noscript",
    "دومينات_تاجس_ه_1": "dominate.tags.h1",
    "دومينات_تاجس_ه_2": "dominate.tags.h2",
    "دومينات_تاجس_ه_3": "dominate.tags.h3",
    "دومينات_تاجس_ه_4": "dominate.tags.h4",
    "دومينات_تاجس_ه_5": "dominate.tags.h5",
    "دومينات_تاجس_ه_6": "dominate.tags.h6",
    "دومينات_تاجس_هتمل": "dominate.tags.html",
    "دومينات_تاجس_هتمل_تاج": "dominate.tags.html_tag",
    "دومينات_تاجس_هجراوب": "dominate.tags.hgroup",
    "دومينات_تاجس_هر": "dominate.tags.hr",
    "دومينات_تاجس_هيدير": "dominate.tags.header",
    "دومينات_تاجس_و": "dominate.tags.u",
    "دومينات_تاجس_وبتجراوب": "dominate.tags.optgroup",
    "دومينات_تاجس_وبجيكت": "dominate.tags.object_",
    "دومينات_تاجس_وبر": "dominate.tags.wbr",
    "دومينات_تاجس_وقت": "dominate.tags.time_",
    "دومينات_تاجس_ول": "dominate.tags.ol",
    "دومينات_تاجس_ول_2": "dominate.tags.ul",
    "دومينات_تاجس_ي": "dominate.tags.i",
    "دومينات_تاجس_يفرام": "dominate.tags.iframe",
    "دومينات_تاجس_يم": "dominate.tags.em",
    "دومينات_تاجس_يمبيد": "dominate.tags.embed",
    "دومينات_تاجس_يمج": "dominate.tags.img",
    "دومينات_تاجس_ينبوت": "dominate.tags.input_",
    "دومينات_تاجس_ينس": "dominate.tags.ins",
    "دومينات_دوم_1_كور_دوم_1_كور": "dominate.dom1core.dom1core",
    "دومينات_دوم_1_كور_دوم_1_كور_ألحق_تشيلد": "dominate.dom1core.dom1core.appendChild",
    "دومينات_دوم_1_كور_دوم_1_كور_جلب_يليمينت_حسب_يد": "dominate.dom1core.dom1core.getElementById",
    "دومينات_دوم_1_كور_دوم_1_كور_جلب_يليمينتس_حسب_تاج_اسم": "dominate.dom1core.dom1core.getElementsByTagName",
    "دومينات_دوم_تاج_اتر": "dominate.dom_tag.attr",
    "دومينات_دوم_تاج_جلب_كورينت": "dominate.dom_tag.get_current",
    "دومينات_دوم_تاج_دوم_تاج": "dominate.dom_tag.dom_tag",
    "دومينات_دوم_تاج_دوم_تاج_أضف": "dominate.dom_tag.dom_tag.add",
    "دومينات_دوم_تاج_دوم_تاج_أضف_راو_نص": "dominate.dom_tag.dom_tag.add_raw_string",
    "دومينات_دوم_تاج_دوم_تاج_احذف": "dominate.dom_tag.dom_tag.remove",
    "دومينات_دوم_تاج_دوم_تاج_احذف_اتريبوت": "dominate.dom_tag.dom_tag.delete_attribute",
    "دومينات_دوم_تاج_دوم_تاج_امسح": "dominate.dom_tag.dom_tag.clear",
    "دومينات_دوم_تاج_دوم_تاج_جلب": "dominate.dom_tag.dom_tag.get",
    "دومينات_دوم_تاج_دوم_تاج_ريندير": "dominate.dom_tag.dom_tag.render",
    "دومينات_دوم_تاج_دوم_تاج_ضبط_اتريبوت": "dominate.dom_tag.dom_tag.set_attribute",
    "دومينات_دوم_تاج_دوم_تاج_كلين_اتريبوت": "dominate.dom_tag.dom_tag.clean_attribute",
    "دومينات_دوم_تاج_دوم_تاج_كلين_زوج": "dominate.dom_tag.dom_tag.clean_pair",
    "دومينات_سفج_إيقاف": "dominate.svg.stop",
    "دومينات_سفج_انيمات": "dominate.svg.animate",
    "دومينات_سفج_انيمات_ترانسفورم": "dominate.svg.animateTransform",
    "دومينات_سفج_انيمات_موتيون": "dominate.svg.animateMotion",
    "دومينات_سفج_باتيرن": "dominate.svg.pattern",
    "دومينات_سفج_بوليجون": "dominate.svg.polygon",
    "دومينات_سفج_بوليلين": "dominate.svg.polyline",
    "دومينات_سفج_تسبان": "dominate.svg.tspan",
    "دومينات_سفج_تيتل": "dominate.svg.title",
    "دومينات_سفج_ج": "dominate.svg.g",
    "دومينات_سفج_ديسك": "dominate.svg.desc",
    "دومينات_سفج_ديفس": "dominate.svg.defs",
    "دومينات_سفج_راديال_جرادينت": "dominate.svg.radialGradient",
    "دومينات_سفج_ريكت": "dominate.svg.rect",
    "دومينات_سفج_سطر": "dominate.svg.line",
    "دومينات_سفج_سفج": "dominate.svg.svg",
    "دومينات_سفج_سفج_تاج": "dominate.svg.svg_tag",
    "دومينات_سفج_سفج_تاج_كلين_اتريبوت": "dominate.svg.svg_tag.clean_attribute",
    "دومينات_سفج_سويتش": "dominate.svg.switch",
    "دومينات_سفج_سيركل": "dominate.svg.circle",
    "دومينات_سفج_سيمبول": "dominate.svg.symbol",
    "دومينات_سفج_صفّي": "dominate.svg.filter",
    "دومينات_سفج_عرض": "dominate.svg.view",
    "دومينات_سفج_في_التفاف_ماتريكس": "dominate.svg.feConvolveMatrix",
    "دومينات_سفج_في_بليند": "dominate.svg.feBlend",
    "دومينات_سفج_في_بوينت_ليغت": "dominate.svg.fePointLight",
    "دومينات_سفج_في_توربولينك": "dominate.svg.feTurbulence",
    "دومينات_سفج_في_تيل": "dominate.svg.feTile",
    "دومينات_سفج_في_جاوسيان_بلور": "dominate.svg.feGaussianBlur",
    "دومينات_سفج_في_ديسبلاسيمينت_طبّق": "dominate.svg.feDisplacementMap",
    "دومينات_سفج_في_ديستانت_ليغت": "dominate.svg.feDistantLight",
    "دومينات_سفج_في_ديفوس_ليغتينج": "dominate.svg.feDiffuseLighting",
    "دومينات_سفج_في_سبوت_ليغت": "dominate.svg.feSpotLight",
    "دومينات_سفج_في_سبيكولار_ليغتينج": "dominate.svg.feSpecularLighting",
    "دومينات_سفج_في_فلود": "dominate.svg.feFlood",
    "دومينات_سفج_في_كولور_ماتريكس": "dominate.svg.feColorMatrix",
    "دومينات_سفج_في_كومبوسيت": "dominate.svg.feComposite",
    "دومينات_سفج_في_كومبونينت_ترانسفير": "dominate.svg.feComponentTransfer",
    "دومينات_سفج_في_مورفولوجي": "dominate.svg.feMorphology",
    "دومينات_سفج_في_ميرج": "dominate.svg.feMerge",
    "دومينات_سفج_في_وفسيت": "dominate.svg.feOffset",
    "دومينات_سفج_في_يماج": "dominate.svg.feImage",
    "دومينات_سفج_كليب_مسار": "dominate.svg.clipPath",
    "دومينات_سفج_لينير_جرادينت": "dominate.svg.linearGradient",
    "دومينات_سفج_ماركير": "dominate.svg.marker",
    "دومينات_سفج_ماسك": "dominate.svg.mask",
    "دومينات_سفج_مباث": "dominate.svg.mpath",
    "دومينات_سفج_مسار": "dominate.svg.path",
    "دومينات_سفج_نص": "dominate.svg.text",
    "دومينات_سفج_نص_مسار": "dominate.svg.textPath",
    "دومينات_سفج_وس": "dominate.svg.use",
    "دومينات_سفج_يليبس": "dominate.svg.ellipse",
    "دومينات_سفج_يماج": "dominate.svg.image",
    "دومينات_وتيل_تضمين": "dominate.util.include",
    "دومينات_وتيل_راو": "dominate.util.raw",
    "دومينات_وتيل_سيستيم": "dominate.util.system",
    "دومينات_وتيل_كسول": "dominate.util.lazy",
    "دومينات_وتيل_كونتينير": "dominate.util.container",
    "دومينات_وتيل_نص": "dominate.util.text",
    "دومينات_وتيل_ورل_ونيسكاب": "dominate.util.url_unescape",
    "دومينات_وتيل_ورل_يسكاب": "dominate.util.url_escape",
    "دومينات_وتيل_ونيسكاب": "dominate.util.unescape",
    "دومينات_وتيل_يسكاب": "dominate.util.escape",
}

DOMINATE_CONSTS = {
    "دومينات_تاجس_ERR_اتريبوت": "dominate.tags.ERR_ATTRIBUTE",
    "دومينات_تاجس_ERR_كونتيكست": "dominate.tags.ERR_CONTEXT",
    "دومينات_تاجس_ERR_كونتينت": "dominate.tags.ERR_CONTENT",
    "دومينات_تاجس_كومينت_اتريبوت_دونليفيل": "dominate.tags.comment.ATTRIBUTE_DOWNLEVEL",
    "دومينات_تاجس_كومينت_اتريبوت_شرط": "dominate.tags.comment.ATTRIBUTE_CONDITION",
}

IMPORT_MODULES = ['dominate', 'dominate.document', 'dominate.dom1core', 'dominate.dom_tag', 'dominate.svg', 'dominate.tags', 'dominate.util']
IMPORT_CHECK = r"(?<![\w.])(?:dominate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOMINATE_HELP = [
    "# dominate - مكتبة dominate للغة APL",
]

_DOMINATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dominate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOMINATE_CONSTS:
        return DOMINATE_CONSTS[word]
    if word in DOMINATE_FUNCS:
        return DOMINATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOMINATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOMINATE_TOKEN.sub(_dominate_replace, text)
