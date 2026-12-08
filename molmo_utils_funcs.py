"""مولّد تلقائياً — مكتبة molmo_utils لـ APL.

مكتبة molmo_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية molmo_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLMO_UTILS_FUNCS = {
    "مولمو_وتيلس_فيسيون_بروسيس_بروسيس_فيسيون_معلومات": "molmo_utils.vision_process.process_vision_info",
    "مولمو_وتيلس_فيسيون_بروسيس_جلب_كانديدات_تارجيت_فبس": "molmo_utils.vision_process.get_candidate_target_fps",
    "مولمو_وتيلس_فيسيون_بروسيس_حمّل_فيديو_بياف_نوسيك": "molmo_utils.vision_process.load_video_pyav_noseek",
    "مولمو_وتيلس_فيسيون_بروسيس_حمّل_فيديو_تورتشكوديك": "molmo_utils.vision_process.load_video_torchcodec",
    "مولمو_وتيلس_فيسيون_بروسيس_حمّل_فيديو_ديكورد": "molmo_utils.vision_process.load_video_decord",
    "مولمو_وتيلس_فيسيون_بروسيس_سيتوب_بيل": "molmo_utils.vision_process.setup_pil",
    "مولمو_وتيلس_فيسيون_بروسيس_عينة_تيميس": "molmo_utils.vision_process.sample_times",
    "مولمو_وتيلس_فيسيون_بروسيس_فيتش_فيديو": "molmo_utils.vision_process.fetch_video",
    "مولمو_وتيلس_فيسيون_بروسيس_فيتش_يماج": "molmo_utils.vision_process.fetch_image",
    "مولمو_وتيلس_فيسيون_بروسيس_هل_تورتشكوديك_افيلابل": "molmo_utils.vision_process.is_torchcodec_available",
    "مولمو_وتيلس_فيسيون_بروسيس_هل_ديكورد_افيلابل": "molmo_utils.vision_process.is_decord_available",
    "مولمو_وتيلس_فيسيون_بروسيس_يكستراكت_فيسيون_معلومات": "molmo_utils.vision_process.extract_vision_info",
}

MOLMO_UTILS_CONSTS = {
    "مولمو_وتيلس_فيرسيون_فيرسيون": "molmo_utils.version.VERSION",
    "مولمو_وتيلس_فيرسيون_فيرسيون_SHORT": "molmo_utils.version.VERSION_SHORT",
    "مولمو_وتيلس_فيسيون_بروسيس_FRAME_عينة_MODE": "molmo_utils.vision_process.FRAME_SAMPLE_MODE",
    "مولمو_وتيلس_فيسيون_بروسيس_MAX_FPS": "molmo_utils.vision_process.MAX_FPS",
    "مولمو_وتيلس_فيسيون_بروسيس_MAX_NUM_وركيرس_FETCH_VIDEO": "molmo_utils.vision_process.MAX_NUM_WORKERS_FETCH_VIDEO",
    "مولمو_وتيلس_فيسيون_بروسيس_MAX_VIDEO_FPS": "molmo_utils.vision_process.MAX_VIDEO_FPS",
    "مولمو_وتيلس_فيسيون_بروسيس_MAX_فراميس": "molmo_utils.vision_process.MAX_FRAMES",
    "مولمو_وتيلس_فيسيون_بروسيس_سامبلينج_FPS": "molmo_utils.vision_process.SAMPLING_FPS",
}

IMPORT_MODULES = ['molmo_utils', 'molmo_utils.version', 'molmo_utils.vision_process']
IMPORT_CHECK = r"(?<![\w.])(?:molmo_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLMO_UTILS_HELP = [
    "# molmo_utils - مكتبة molmo_utils للغة APL",
]

_MOLMO_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _molmo_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLMO_UTILS_CONSTS:
        return MOLMO_UTILS_CONSTS[word]
    if word in MOLMO_UTILS_FUNCS:
        return MOLMO_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLMO_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLMO_UTILS_TOKEN.sub(_molmo_utils_replace, text)
