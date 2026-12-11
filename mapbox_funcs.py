"""مولّد تلقائياً — مكتبة mapbox لـ APL.

مكتبة mapbox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mapbox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAPBOX_FUNCS = {
    "مابوكس_سيرفيسيس_أساس_سيرفيك": "mapbox.services.base.Service",
    "مابوكس_سيرفيسيس_أساس_سيرفيك_هاندل_هتب_خطأ": "mapbox.services.base.Service.handle_http_error",
    "مابوكس_سيرفيسيس_أساس_سيسيون": "mapbox.services.base.Session",
    "مابوكس_سيرفيسيس_اناليتيكس_اناليتيكس": "mapbox.services.analytics.Analytics",
    "مابوكس_سيرفيسيس_اناليتيكس_اناليتيكس_اناليتيكس": "mapbox.services.analytics.Analytics.analytics",
    "مابوكس_سيرفيسيس_تيليكويري_تيليكويري": "mapbox.services.tilequery.Tilequery",
    "مابوكس_سيرفيسيس_تيليكويري_تيليكويري_تيليكويري": "mapbox.services.tilequery.Tilequery.tilequery",
    "مابوكس_سيرفيسيس_جيوكودينج_جيوكودير": "mapbox.services.geocoding.Geocoder",
    "مابوكس_سيرفيسيس_جيوكودينج_جيوكودير_اعكس": "mapbox.services.geocoding.Geocoder.reverse",
    "مابوكس_سيرفيسيس_جيوكودينج_جيوكودير_فوروارد": "mapbox.services.geocoding.Geocoder.forward",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس": "mapbox.services.datasets.Datasets",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس_إنشاء": "mapbox.services.datasets.Datasets.create",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس_احذف_داتاسيت": "mapbox.services.datasets.Datasets.delete_dataset",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس_احذف_فيتور": "mapbox.services.datasets.Datasets.delete_feature",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس_اقرأ_داتاسيت": "mapbox.services.datasets.Datasets.read_dataset",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس_اقرأ_فيتور": "mapbox.services.datasets.Datasets.read_feature",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس_حدّث_داتاسيت": "mapbox.services.datasets.Datasets.update_dataset",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس_حدّث_فيتور": "mapbox.services.datasets.Datasets.update_feature",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس_قائمة": "mapbox.services.datasets.Datasets.list",
    "مابوكس_سيرفيسيس_داتاسيتس_داتاسيتس_قائمة_فيتوريس": "mapbox.services.datasets.Datasets.list_features",
    "مابوكس_سيرفيسيس_ديريكتيونس_ديريكتيونس": "mapbox.services.directions.Directions",
    "مابوكس_سيرفيسيس_ديريكتيونس_ديريكتيونس_ديريكتيونس": "mapbox.services.directions.Directions.directions",
    "مابوكس_سيرفيسيس_ستاتيك_ستاتيك": "mapbox.services.static.Static",
    "مابوكس_سيرفيسيس_ستاتيك_ستاتيك_يماج": "mapbox.services.static.Static.image",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_ستاتيك_ستيل": "mapbox.services.static_style.StaticStyle",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_ستاتيك_ستيل_تيل": "mapbox.services.static_style.StaticStyle.tile",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_ستاتيك_ستيل_ومتس": "mapbox.services.static_style.StaticStyle.wmts",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_ستاتيك_ستيل_يماج": "mapbox.services.static_style.StaticStyle.image",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_فاليدات_بيتش": "mapbox.services.static_style.validate_pitch",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_فاليدات_بيرينج": "mapbox.services.static_style.validate_bearing",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_فاليدات_لات": "mapbox.services.static_style.validate_lat",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_فاليدات_لون": "mapbox.services.static_style.validate_lon",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_فاليدات_وفيرلي": "mapbox.services.static_style.validate_overlay",
    "مابوكس_سيرفيسيس_ستاتيك_ستيل_فاليدات_يماج_حجم": "mapbox.services.static_style.validate_image_size",
    "مابوكس_سيرفيسيس_سورفاك_سورفاك": "mapbox.services.surface.Surface",
    "مابوكس_سيرفيسيس_سورفاك_سورفاك_سورفاك": "mapbox.services.surface.Surface.surface",
    "مابوكس_سيرفيسيس_مابس_مابس": "mapbox.services.maps.Maps",
    "مابوكس_سيرفيسيس_مابس_مابس_تيل": "mapbox.services.maps.Maps.tile",
    "مابوكس_سيرفيسيس_مابس_مابس_فيتوريس": "mapbox.services.maps.Maps.features",
    "مابوكس_سيرفيسيس_مابس_مابس_ماركير": "mapbox.services.maps.Maps.marker",
    "مابوكس_سيرفيسيس_مابس_مابس_ميتاداتا": "mapbox.services.maps.Maps.metadata",
    "مابوكس_سيرفيسيس_مابماتشينج_طبّق_ماتشير": "mapbox.services.mapmatching.MapMatcher",
    "مابوكس_سيرفيسيس_مابماتشينج_طبّق_ماتشير_طابق": "mapbox.services.mapmatching.MapMatcher.match",
    "مابوكس_سيرفيسيس_ماتريكس_ديريكتيونس_ماتريكس": "mapbox.services.matrix.DirectionsMatrix",
    "مابوكس_سيرفيسيس_ماتريكس_ديريكتيونس_ماتريكس_ماتريكس": "mapbox.services.matrix.DirectionsMatrix.matrix",
    "مابوكس_سيرفيسيس_وبلودس_وبلودير": "mapbox.services.uploads.Uploader",
    "مابوكس_سيرفيسيس_وبلودس_وبلودير_إنشاء": "mapbox.services.uploads.Uploader.create",
    "مابوكس_سيرفيسيس_وبلودس_وبلودير_احذف": "mapbox.services.uploads.Uploader.delete",
    "مابوكس_سيرفيسيس_وبلودس_وبلودير_ستاتوس": "mapbox.services.uploads.Uploader.status",
    "مابوكس_سيرفيسيس_وبلودس_وبلودير_ستاج": "mapbox.services.uploads.Uploader.stage",
    "مابوكس_سيرفيسيس_وبلودس_وبلودير_قائمة": "mapbox.services.uploads.Uploader.list",
    "مابوكس_سيرفيسيس_وبلودس_وبلودير_وبلود": "mapbox.services.uploads.Uploader.upload",
    "مابوكس_وتيلس_نورماليز_جيوجسون_فيتوريكوليكتيون": "mapbox.utils.normalize_geojson_featurecollection",
    "مابوكس_يرورس_HTTP_خطأ": "mapbox.errors.HTTPError",
    "مابوكس_يرورس_توكين_خطأ": "mapbox.errors.TokenError",
    "مابوكس_يرورس_فاليداتيون_خطأ": "mapbox.errors.ValidationError",
    "مابوكس_يرورس_مابوكس_ديبريكاتيون_وارنينج": "mapbox.errors.MapboxDeprecationWarning",
    "مابوكس_يرورس_يماج_حجم_خطأ": "mapbox.errors.ImageSizeError",
    "مابوكس_يرورس_ينبوت_حجم_خطأ": "mapbox.errors.InputSizeError",
    "مابوكس_يرورس_ينفاليد_باراميتير_خطأ": "mapbox.errors.InvalidParameterError",
    "مابوكس_يرورس_ينفاليد_بروفيل_خطأ": "mapbox.errors.InvalidProfileError",
    "مابوكس_يرورس_ينفاليد_بلاك_نوع_خطأ": "mapbox.errors.InvalidPlaceTypeError",
    "مابوكس_يرورس_ينفاليد_بيريود_خطأ": "mapbox.errors.InvalidPeriodError",
    "مابوكس_يرورس_ينفاليد_رو_خطأ": "mapbox.errors.InvalidRowError",
    "مابوكس_يرورس_ينفاليد_ريساورك_نوع_خطأ": "mapbox.errors.InvalidResourceTypeError",
    "مابوكس_يرورس_ينفاليد_زوم_خطأ": "mapbox.errors.InvalidZoomError",
    "مابوكس_يرورس_ينفاليد_فيتور_خطأ": "mapbox.errors.InvalidFeatureError",
    "مابوكس_يرورس_ينفاليد_فيتور_فورمات_خطأ": "mapbox.errors.InvalidFeatureFormatError",
    "مابوكس_يرورس_ينفاليد_كاونتري_كود_خطأ": "mapbox.errors.InvalidCountryCodeError",
    "مابوكس_يرورس_ينفاليد_كورد_خطأ": "mapbox.errors.InvalidCoordError",
    "مابوكس_يرورس_ينفاليد_كولور_خطأ": "mapbox.errors.InvalidColorError",
    "مابوكس_يرورس_ينفاليد_كولومن_خطأ": "mapbox.errors.InvalidColumnError",
    "مابوكس_يرورس_ينفاليد_لابيل_خطأ": "mapbox.errors.InvalidLabelError",
    "مابوكس_يرورس_ينفاليد_ماركير_اسم_خطأ": "mapbox.errors.InvalidMarkerNameError",
    "مابوكس_يرورس_ينفاليد_ملف_خطأ": "mapbox.errors.InvalidFileError",
    "مابوكس_يرورس_ينفاليد_ملف_فورمات_خطأ": "mapbox.errors.InvalidFileFormatError",
    "مابوكس_يرورس_ينفاليد_وسيرنام_خطأ": "mapbox.errors.InvalidUsernameError",
    "مابوكس_يرورس_ينفاليد_يد": "mapbox.errors.InvalidId",
    "مابوكس_ينكودينج_اقرأ_بوينتس": "mapbox.encoding.read_points",
    "مابوكس_ينكودينج_ينكود_بوليلين": "mapbox.encoding.encode_polyline",
    "مابوكس_ينكودينج_ينكود_كورديناتيس_جسون": "mapbox.encoding.encode_coordinates_json",
    "مابوكس_ينكودينج_ينكود_ويبوينتس": "mapbox.encoding.encode_waypoints",
}

MAPBOX_CONSTS = {
}

IMPORT_MODULES = ['mapbox', 'mapbox.encoding', 'mapbox.errors', 'mapbox.services.analytics', 'mapbox.services.base', 'mapbox.services.datasets', 'mapbox.services.directions', 'mapbox.services.geocoding', 'mapbox.services.mapmatching', 'mapbox.services.maps', 'mapbox.services.matrix', 'mapbox.services.static', 'mapbox.services.static_style', 'mapbox.services.surface', 'mapbox.services.tilequery', 'mapbox.services.uploads', 'mapbox.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mapbox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAPBOX_HELP = [
    "# mapbox - مكتبة mapbox للغة APL",
]

_MAPBOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mapbox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAPBOX_CONSTS:
        return MAPBOX_CONSTS[word]
    if word in MAPBOX_FUNCS:
        return MAPBOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAPBOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAPBOX_TOKEN.sub(_mapbox_replace, text)
