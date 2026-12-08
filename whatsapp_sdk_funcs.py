"""مولّد تلقائياً — مكتبة whatsapp_sdk لـ APL.

مكتبة whatsapp_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية whatsapp_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHATSAPP_SDK_FUNCS = {
    "وهاتساب_سدك_إعداد_وهاتس_اب_إعداد": "whatsapp_sdk.config.WhatsAppConfig",
    "وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك": "whatsapp_sdk.services.templates.TemplatesService",
    "وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_إنشاء": "whatsapp_sdk.services.templates.TemplatesService.create",
    "وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_احذف": "whatsapp_sdk.services.templates.TemplatesService.delete",
    "وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_جلب": "whatsapp_sdk.services.templates.TemplatesService.get",
    "وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_حدّث": "whatsapp_sdk.services.templates.TemplatesService.update",
    "وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_سيند": "whatsapp_sdk.services.templates.TemplatesService.send",
    "وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_قائمة": "whatsapp_sdk.services.templates.TemplatesService.list",
    "وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك": "whatsapp_sdk.services.media.MediaService",
    "وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_احذف": "whatsapp_sdk.services.media.MediaService.delete",
    "وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_جلب_ورل": "whatsapp_sdk.services.media.MediaService.get_url",
    "وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_دونلود": "whatsapp_sdk.services.media.MediaService.download",
    "وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_دونلود_إلى_ملف": "whatsapp_sdk.services.media.MediaService.download_to_file",
    "وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_وبلود": "whatsapp_sdk.services.media.MediaService.upload",
    "وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_وبلود_فروم_بايتات": "whatsapp_sdk.services.media.MediaService.upload_from_bytes",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك": "whatsapp_sdk.services.messages.MessagesService",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_اوديو": "whatsapp_sdk.services.messages.MessagesService.send_audio",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_تيبينج_ينديكاتور": "whatsapp_sdk.services.messages.MessagesService.send_typing_indicator",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_دوكومينت": "whatsapp_sdk.services.messages.MessagesService.send_document",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_ستيكير": "whatsapp_sdk.services.messages.MessagesService.send_sticker",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_فيديو": "whatsapp_sdk.services.messages.MessagesService.send_video",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_كونتاكت": "whatsapp_sdk.services.messages.MessagesService.send_contact",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_لوكاتيون": "whatsapp_sdk.services.messages.MessagesService.send_location",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_نص": "whatsapp_sdk.services.messages.MessagesService.send_text",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_يماج": "whatsapp_sdk.services.messages.MessagesService.send_image",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_ينتيراكتيف": "whatsapp_sdk.services.messages.MessagesService.send_interactive",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_مارك_اس_اقرأ": "whatsapp_sdk.services.messages.MessagesService.mark_as_read",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك": "whatsapp_sdk.services.webhooks.WebhooksService",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_بارس_يفينت": "whatsapp_sdk.services.webhooks.WebhooksService.parse_event",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_بروسيس_ستاتوس": "whatsapp_sdk.services.webhooks.WebhooksService.process_status",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_بروسيس_ميساج": "whatsapp_sdk.services.webhooks.WebhooksService.process_message",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_فيريفي_توكين": "whatsapp_sdk.services.webhooks.WebhooksService.verify_token",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_فيريفي_سيجناتور": "whatsapp_sdk.services.webhooks.WebhooksService.verify_signature",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_هاندل_فيريفيكاتيون": "whatsapp_sdk.services.webhooks.WebhooksService.handle_verification",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_هاندل_يفينت": "whatsapp_sdk.services.webhooks.WebhooksService.handle_event",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_يكستراكت_ستاتوسيس": "whatsapp_sdk.services.webhooks.WebhooksService.extract_statuses",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_يكستراكت_ميساجيس": "whatsapp_sdk.services.webhooks.WebhooksService.extract_messages",
    "وهاتساب_سدك_كلينت_وهاتس_اب_كلينت": "whatsapp_sdk.client.WhatsAppClient",
    "وهاتساب_سدك_كلينت_وهاتس_اب_كلينت_فروم_ينف": "whatsapp_sdk.client.WhatsAppClient.from_env",
    "وهاتساب_سدك_موديلس_أساس_أساس_ريسبونس": "whatsapp_sdk.models.base.BaseResponse",
    "وهاتساب_سدك_موديلس_أساس_باجيناتيون_كورسور": "whatsapp_sdk.models.base.PaginationCursor",
    "وهاتساب_سدك_موديلس_أساس_باجيناتيون_معلومات": "whatsapp_sdk.models.base.PaginationInfo",
    "وهاتساب_سدك_موديلس_أساس_خطأ": "whatsapp_sdk.models.base.Error",
    "وهاتساب_سدك_موديلس_أساس_خطأ_ريسبونس": "whatsapp_sdk.models.base.ErrorResponse",
    "وهاتساب_سدك_موديلس_أساس_كونتاكت": "whatsapp_sdk.models.base.Contact",
    "وهاتساب_سدك_موديلس_أساس_ميساج": "whatsapp_sdk.models.base.Message",
    "وهاتساب_سدك_موديلس_أساس_ميساج_ريسبونس": "whatsapp_sdk.models.base.MessageResponse",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات": "whatsapp_sdk.models.templates.Template",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_احذف_ريسبونس": "whatsapp_sdk.models.templates.TemplateDeleteResponse",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_اناليتيكس": "whatsapp_sdk.models.templates.TemplateAnalytics",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_بوتون": "whatsapp_sdk.models.templates.TemplateButton",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_بودي_يكسامبل": "whatsapp_sdk.models.templates.TemplateBodyExample",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_ريسبونس": "whatsapp_sdk.models.templates.TemplateResponse",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_قائمة_ريسبونس": "whatsapp_sdk.models.templates.TemplateListResponse",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_كومبونينت_ديفينيتيون": "whatsapp_sdk.models.templates.TemplateComponentDefinition",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_هيدير_يكسامبل": "whatsapp_sdk.models.templates.TemplateHeaderExample",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_يكسامبل": "whatsapp_sdk.models.templates.TemplateExample",
    "وهاتساب_سدك_موديلس_تيمبلاتيس_ميساج_تيمبلات_حدّث": "whatsapp_sdk.models.templates.MessageTemplateUpdate",
    "وهاتساب_سدك_موديلس_كونتاكتس_ادريس": "whatsapp_sdk.models.contacts.Address",
    "وهاتساب_سدك_موديلس_كونتاكتس_اسم": "whatsapp_sdk.models.contacts.Name",
    "وهاتساب_سدك_موديلس_كونتاكتس_ريسيفيد_كونتاكت": "whatsapp_sdk.models.contacts.ReceivedContact",
    "وهاتساب_سدك_موديلس_كونتاكتس_فون": "whatsapp_sdk.models.contacts.Phone",
    "وهاتساب_سدك_موديلس_كونتاكتس_كونتاكت": "whatsapp_sdk.models.contacts.Contact",
    "وهاتساب_سدك_موديلس_كونتاكتس_كونتاكت_ميساج": "whatsapp_sdk.models.contacts.ContactMessage",
    "وهاتساب_سدك_موديلس_كونتاكتس_ورجانيزاتيون": "whatsapp_sdk.models.contacts.Organization",
    "وهاتساب_سدك_موديلس_كونتاكتس_ورل": "whatsapp_sdk.models.contacts.Url",
    "وهاتساب_سدك_موديلس_كونتاكتس_يميل": "whatsapp_sdk.models.contacts.Email",
    "وهاتساب_سدك_موديلس_ميديا_ريسومابل_وبلود_سيسيون": "whatsapp_sdk.models.media.ResumableUploadSession",
    "وهاتساب_سدك_موديلس_ميديا_سوبورتيد_ميديا_أنواع": "whatsapp_sdk.models.media.SupportedMediaTypes",
    "وهاتساب_سدك_موديلس_ميديا_ميديا_URL_ريسبونس": "whatsapp_sdk.models.media.MediaURLResponse",
    "وهاتساب_سدك_موديلس_ميديا_ميديا_احذف_ريسبونس": "whatsapp_sdk.models.media.MediaDeleteResponse",
    "وهاتساب_سدك_موديلس_ميديا_ميديا_وبلود_ريسبونس": "whatsapp_sdk.models.media.MediaUploadResponse",
    "وهاتساب_سدك_موديلس_ميديا_ميديا_وبلود_ريكويست": "whatsapp_sdk.models.media.MediaUploadRequest",
    "وهاتساب_سدك_موديلس_ميساجيس_اوديو_ميساج": "whatsapp_sdk.models.messages.AudioMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_اوديو_ميساج_فاليدات_ميديا_ساورك": "whatsapp_sdk.models.messages.AudioMessage.validate_media_source",
    "وهاتساب_سدك_موديلس_ميساجيس_بوتون": "whatsapp_sdk.models.messages.Button",
    "وهاتساب_سدك_موديلس_ميساجيس_تيمبلات_باراميتير": "whatsapp_sdk.models.messages.TemplateParameter",
    "وهاتساب_سدك_موديلس_ميساجيس_تيمبلات_كومبونينت": "whatsapp_sdk.models.messages.TemplateComponent",
    "وهاتساب_سدك_موديلس_ميساجيس_تيمبلات_لانجواج": "whatsapp_sdk.models.messages.TemplateLanguage",
    "وهاتساب_سدك_موديلس_ميساجيس_تيمبلات_ميساج": "whatsapp_sdk.models.messages.TemplateMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_دوكومينت_ميساج": "whatsapp_sdk.models.messages.DocumentMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_دوكومينت_ميساج_فاليدات_ميديا_ساورك": "whatsapp_sdk.models.messages.DocumentMessage.validate_media_source",
    "وهاتساب_سدك_موديلس_ميساجيس_ريكتيون_ميساج": "whatsapp_sdk.models.messages.ReactionMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_ستيكير_ميساج": "whatsapp_sdk.models.messages.StickerMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_ستيكير_ميساج_فاليدات_ميديا_ساورك": "whatsapp_sdk.models.messages.StickerMessage.validate_media_source",
    "وهاتساب_سدك_موديلس_ميساجيس_سيكتيون": "whatsapp_sdk.models.messages.Section",
    "وهاتساب_سدك_موديلس_ميساجيس_فيديو_ميساج": "whatsapp_sdk.models.messages.VideoMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_فيديو_ميساج_فاليدات_ميديا_ساورك": "whatsapp_sdk.models.messages.VideoMessage.validate_media_source",
    "وهاتساب_سدك_موديلس_ميساجيس_لوكاتيون_ميساج": "whatsapp_sdk.models.messages.LocationMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_ميساج_ستاتوس": "whatsapp_sdk.models.messages.MessageStatus",
    "وهاتساب_سدك_موديلس_ميساجيس_نص_ميساج": "whatsapp_sdk.models.messages.TextMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_يماج_ميساج": "whatsapp_sdk.models.messages.ImageMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_يماج_ميساج_فاليدات_ميديا_ساورك": "whatsapp_sdk.models.messages.ImageMessage.validate_media_source",
    "وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_اكتيون": "whatsapp_sdk.models.messages.InteractiveAction",
    "وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_بودي": "whatsapp_sdk.models.messages.InteractiveBody",
    "وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_فوتير": "whatsapp_sdk.models.messages.InteractiveFooter",
    "وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_ميساج": "whatsapp_sdk.models.messages.InteractiveMessage",
    "وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_هيدير": "whatsapp_sdk.models.messages.InteractiveHeader",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_اوديو_ميساج": "whatsapp_sdk.models.webhooks.WebhookAudioMessage",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_بوتون_ريبلي": "whatsapp_sdk.models.webhooks.WebhookButtonReply",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_تشانج": "whatsapp_sdk.models.webhooks.WebhookChange",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_دوكومينت_ميساج": "whatsapp_sdk.models.webhooks.WebhookDocumentMessage",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ريكتيون_ميساج": "whatsapp_sdk.models.webhooks.WebhookReactionMessage",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ستاتوس": "whatsapp_sdk.models.webhooks.WebhookStatus",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ستيكير_ميساج": "whatsapp_sdk.models.webhooks.WebhookStickerMessage",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_فيديو_ميساج": "whatsapp_sdk.models.webhooks.WebhookVideoMessage",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_فيريفيكاتيون": "whatsapp_sdk.models.webhooks.WebhookVerification",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_قائمة_ريبلي": "whatsapp_sdk.models.webhooks.WebhookListReply",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_قيمة": "whatsapp_sdk.models.webhooks.WebhookValue",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_كونتاكت": "whatsapp_sdk.models.webhooks.WebhookContact",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_كونتيكست": "whatsapp_sdk.models.webhooks.WebhookContext",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_لوكاتيون_ميساج": "whatsapp_sdk.models.webhooks.WebhookLocationMessage",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ميتاداتا": "whatsapp_sdk.models.webhooks.WebhookMetadata",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ميساج": "whatsapp_sdk.models.webhooks.WebhookMessage",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_نص_ميساج": "whatsapp_sdk.models.webhooks.WebhookTextMessage",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_يفينت": "whatsapp_sdk.models.webhooks.WebhookEvent",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_يماج_ميساج": "whatsapp_sdk.models.webhooks.WebhookImageMessage",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ينتري": "whatsapp_sdk.models.webhooks.WebhookEntry",
    "وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ينتيراكتيف_ميساج": "whatsapp_sdk.models.webhooks.WebhookInteractiveMessage",
    "وهاتساب_سدك_هتب_كلينت_HTTP_كلينت": "whatsapp_sdk.http_client.HTTPClient",
    "وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_أغلق": "whatsapp_sdk.http_client.HTTPClient.close",
    "وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_احذف": "whatsapp_sdk.http_client.HTTPClient.delete",
    "وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_بوست": "whatsapp_sdk.http_client.HTTPClient.post",
    "وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_جلب": "whatsapp_sdk.http_client.HTTPClient.get",
    "وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_دونلود_بيناري": "whatsapp_sdk.http_client.HTTPClient.download_binary",
    "وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_وبلود_مولتيبارت": "whatsapp_sdk.http_client.HTTPClient.upload_multipart",
    "وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_API_خطأ": "whatsapp_sdk.exceptions.WhatsAppAPIError",
    "وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_إعداد_خطأ": "whatsapp_sdk.exceptions.WhatsAppConfigError",
    "وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_اوثينتيكاتيون_خطأ": "whatsapp_sdk.exceptions.WhatsAppAuthenticationError",
    "وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_خطأ": "whatsapp_sdk.exceptions.WhatsAppError",
    "وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_فاليداتيون_خطأ": "whatsapp_sdk.exceptions.WhatsAppValidationError",
    "وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_معدل_حد_خطأ": "whatsapp_sdk.exceptions.WhatsAppRateLimitError",
    "وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_مهلة_خطأ": "whatsapp_sdk.exceptions.WhatsAppTimeoutError",
    "وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_ميديا_خطأ": "whatsapp_sdk.exceptions.WhatsAppMediaError",
    "وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_ويبهوك_خطأ": "whatsapp_sdk.exceptions.WhatsAppWebhookError",
}

WHATSAPP_SDK_CONSTS = {
    "وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_TYPE_تشيكينج": "whatsapp_sdk.services.templates.TYPE_CHECKING",
    "وهاتساب_سدك_سيرفيسيس_ميديا_TYPE_تشيكينج": "whatsapp_sdk.services.media.TYPE_CHECKING",
    "وهاتساب_سدك_سيرفيسيس_ميساجيس_TYPE_تشيكينج": "whatsapp_sdk.services.messages.TYPE_CHECKING",
    "وهاتساب_سدك_سيرفيسيس_ويبهوكس_TYPE_تشيكينج": "whatsapp_sdk.services.webhooks.TYPE_CHECKING",
    "وهاتساب_سدك_هتب_كلينت_TYPE_تشيكينج": "whatsapp_sdk.http_client.TYPE_CHECKING",
}

IMPORT_MODULES = ['whatsapp_sdk', 'whatsapp_sdk.client', 'whatsapp_sdk.config', 'whatsapp_sdk.exceptions', 'whatsapp_sdk.http_client', 'whatsapp_sdk.models.base', 'whatsapp_sdk.models.contacts', 'whatsapp_sdk.models.media', 'whatsapp_sdk.models.messages', 'whatsapp_sdk.models.templates', 'whatsapp_sdk.models.webhooks', 'whatsapp_sdk.services.media', 'whatsapp_sdk.services.messages', 'whatsapp_sdk.services.templates', 'whatsapp_sdk.services.webhooks']
IMPORT_CHECK = r"(?<![\w.])(?:whatsapp_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHATSAPP_SDK_HELP = [
    "# whatsapp_sdk - مكتبة whatsapp_sdk للغة APL",
]

_WHATSAPP_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _whatsapp_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHATSAPP_SDK_CONSTS:
        return WHATSAPP_SDK_CONSTS[word]
    if word in WHATSAPP_SDK_FUNCS:
        return WHATSAPP_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHATSAPP_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHATSAPP_SDK_TOKEN.sub(_whatsapp_sdk_replace, text)
