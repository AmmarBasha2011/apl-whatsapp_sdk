Last updated: 2026-12-08

# مكتبة whatsapp_sdk للغة APL

مكتبة whatsapp_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `whatsapp_sdk`.

## التثبيت

```
عمار مكتبة تحميل whatsapp_sdk
```

أو من داخل مشروعك:

```apl
استورد whatsapp_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `whatsapp_sdk`، فلازم تكون متسطبة:

```
pip install whatsapp-sdk
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 135، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وهاتساب_سدك_إعداد_وهاتس_اب_إعداد` | `whatsapp_sdk.config.WhatsAppConfig` | دالة |
| `وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك` | `whatsapp_sdk.services.templates.TemplatesService` | دالة |
| `وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_إنشاء` | `whatsapp_sdk.services.templates.TemplatesService.create` | دالة |
| `وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_احذف` | `whatsapp_sdk.services.templates.TemplatesService.delete` | دالة |
| `وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_جلب` | `whatsapp_sdk.services.templates.TemplatesService.get` | دالة |
| `وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_حدّث` | `whatsapp_sdk.services.templates.TemplatesService.update` | دالة |
| `وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_سيند` | `whatsapp_sdk.services.templates.TemplatesService.send` | دالة |
| `وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_تيمبلاتيس_سيرفيك_قائمة` | `whatsapp_sdk.services.templates.TemplatesService.list` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك` | `whatsapp_sdk.services.media.MediaService` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_احذف` | `whatsapp_sdk.services.media.MediaService.delete` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_جلب_ورل` | `whatsapp_sdk.services.media.MediaService.get_url` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_دونلود` | `whatsapp_sdk.services.media.MediaService.download` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_دونلود_إلى_ملف` | `whatsapp_sdk.services.media.MediaService.download_to_file` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_وبلود` | `whatsapp_sdk.services.media.MediaService.upload` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميديا_ميديا_سيرفيك_وبلود_فروم_بايتات` | `whatsapp_sdk.services.media.MediaService.upload_from_bytes` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك` | `whatsapp_sdk.services.messages.MessagesService` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_اوديو` | `whatsapp_sdk.services.messages.MessagesService.send_audio` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_تيبينج_ينديكاتور` | `whatsapp_sdk.services.messages.MessagesService.send_typing_indicator` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_دوكومينت` | `whatsapp_sdk.services.messages.MessagesService.send_document` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_ستيكير` | `whatsapp_sdk.services.messages.MessagesService.send_sticker` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_فيديو` | `whatsapp_sdk.services.messages.MessagesService.send_video` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_كونتاكت` | `whatsapp_sdk.services.messages.MessagesService.send_contact` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_لوكاتيون` | `whatsapp_sdk.services.messages.MessagesService.send_location` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_نص` | `whatsapp_sdk.services.messages.MessagesService.send_text` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_يماج` | `whatsapp_sdk.services.messages.MessagesService.send_image` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_سيند_ينتيراكتيف` | `whatsapp_sdk.services.messages.MessagesService.send_interactive` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_ميساجيس_سيرفيك_مارك_اس_اقرأ` | `whatsapp_sdk.services.messages.MessagesService.mark_as_read` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك` | `whatsapp_sdk.services.webhooks.WebhooksService` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_بارس_يفينت` | `whatsapp_sdk.services.webhooks.WebhooksService.parse_event` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_بروسيس_ستاتوس` | `whatsapp_sdk.services.webhooks.WebhooksService.process_status` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_بروسيس_ميساج` | `whatsapp_sdk.services.webhooks.WebhooksService.process_message` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_فيريفي_توكين` | `whatsapp_sdk.services.webhooks.WebhooksService.verify_token` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_فيريفي_سيجناتور` | `whatsapp_sdk.services.webhooks.WebhooksService.verify_signature` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_هاندل_فيريفيكاتيون` | `whatsapp_sdk.services.webhooks.WebhooksService.handle_verification` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_هاندل_يفينت` | `whatsapp_sdk.services.webhooks.WebhooksService.handle_event` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_يكستراكت_ستاتوسيس` | `whatsapp_sdk.services.webhooks.WebhooksService.extract_statuses` | دالة |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_ويبهوكس_سيرفيك_يكستراكت_ميساجيس` | `whatsapp_sdk.services.webhooks.WebhooksService.extract_messages` | دالة |
| `وهاتساب_سدك_كلينت_وهاتس_اب_كلينت` | `whatsapp_sdk.client.WhatsAppClient` | دالة |
| `وهاتساب_سدك_كلينت_وهاتس_اب_كلينت_فروم_ينف` | `whatsapp_sdk.client.WhatsAppClient.from_env` | دالة |
| `وهاتساب_سدك_موديلس_أساس_أساس_ريسبونس` | `whatsapp_sdk.models.base.BaseResponse` | دالة |
| `وهاتساب_سدك_موديلس_أساس_باجيناتيون_كورسور` | `whatsapp_sdk.models.base.PaginationCursor` | دالة |
| `وهاتساب_سدك_موديلس_أساس_باجيناتيون_معلومات` | `whatsapp_sdk.models.base.PaginationInfo` | دالة |
| `وهاتساب_سدك_موديلس_أساس_خطأ` | `whatsapp_sdk.models.base.Error` | دالة |
| `وهاتساب_سدك_موديلس_أساس_خطأ_ريسبونس` | `whatsapp_sdk.models.base.ErrorResponse` | دالة |
| `وهاتساب_سدك_موديلس_أساس_كونتاكت` | `whatsapp_sdk.models.base.Contact` | دالة |
| `وهاتساب_سدك_موديلس_أساس_ميساج` | `whatsapp_sdk.models.base.Message` | دالة |
| `وهاتساب_سدك_موديلس_أساس_ميساج_ريسبونس` | `whatsapp_sdk.models.base.MessageResponse` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات` | `whatsapp_sdk.models.templates.Template` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_احذف_ريسبونس` | `whatsapp_sdk.models.templates.TemplateDeleteResponse` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_اناليتيكس` | `whatsapp_sdk.models.templates.TemplateAnalytics` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_بوتون` | `whatsapp_sdk.models.templates.TemplateButton` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_بودي_يكسامبل` | `whatsapp_sdk.models.templates.TemplateBodyExample` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_ريسبونس` | `whatsapp_sdk.models.templates.TemplateResponse` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_قائمة_ريسبونس` | `whatsapp_sdk.models.templates.TemplateListResponse` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_كومبونينت_ديفينيتيون` | `whatsapp_sdk.models.templates.TemplateComponentDefinition` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_هيدير_يكسامبل` | `whatsapp_sdk.models.templates.TemplateHeaderExample` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_تيمبلات_يكسامبل` | `whatsapp_sdk.models.templates.TemplateExample` | دالة |
| `وهاتساب_سدك_موديلس_تيمبلاتيس_ميساج_تيمبلات_حدّث` | `whatsapp_sdk.models.templates.MessageTemplateUpdate` | دالة |
| `وهاتساب_سدك_موديلس_كونتاكتس_ادريس` | `whatsapp_sdk.models.contacts.Address` | دالة |
| `وهاتساب_سدك_موديلس_كونتاكتس_اسم` | `whatsapp_sdk.models.contacts.Name` | دالة |
| `وهاتساب_سدك_موديلس_كونتاكتس_ريسيفيد_كونتاكت` | `whatsapp_sdk.models.contacts.ReceivedContact` | دالة |
| `وهاتساب_سدك_موديلس_كونتاكتس_فون` | `whatsapp_sdk.models.contacts.Phone` | دالة |
| `وهاتساب_سدك_موديلس_كونتاكتس_كونتاكت` | `whatsapp_sdk.models.contacts.Contact` | دالة |
| `وهاتساب_سدك_موديلس_كونتاكتس_كونتاكت_ميساج` | `whatsapp_sdk.models.contacts.ContactMessage` | دالة |
| `وهاتساب_سدك_موديلس_كونتاكتس_ورجانيزاتيون` | `whatsapp_sdk.models.contacts.Organization` | دالة |
| `وهاتساب_سدك_موديلس_كونتاكتس_ورل` | `whatsapp_sdk.models.contacts.Url` | دالة |
| `وهاتساب_سدك_موديلس_كونتاكتس_يميل` | `whatsapp_sdk.models.contacts.Email` | دالة |
| `وهاتساب_سدك_موديلس_ميديا_ريسومابل_وبلود_سيسيون` | `whatsapp_sdk.models.media.ResumableUploadSession` | دالة |
| `وهاتساب_سدك_موديلس_ميديا_سوبورتيد_ميديا_أنواع` | `whatsapp_sdk.models.media.SupportedMediaTypes` | دالة |
| `وهاتساب_سدك_موديلس_ميديا_ميديا_URL_ريسبونس` | `whatsapp_sdk.models.media.MediaURLResponse` | دالة |
| `وهاتساب_سدك_موديلس_ميديا_ميديا_احذف_ريسبونس` | `whatsapp_sdk.models.media.MediaDeleteResponse` | دالة |
| `وهاتساب_سدك_موديلس_ميديا_ميديا_وبلود_ريسبونس` | `whatsapp_sdk.models.media.MediaUploadResponse` | دالة |
| `وهاتساب_سدك_موديلس_ميديا_ميديا_وبلود_ريكويست` | `whatsapp_sdk.models.media.MediaUploadRequest` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_اوديو_ميساج` | `whatsapp_sdk.models.messages.AudioMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_اوديو_ميساج_فاليدات_ميديا_ساورك` | `whatsapp_sdk.models.messages.AudioMessage.validate_media_source` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_بوتون` | `whatsapp_sdk.models.messages.Button` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_تيمبلات_باراميتير` | `whatsapp_sdk.models.messages.TemplateParameter` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_تيمبلات_كومبونينت` | `whatsapp_sdk.models.messages.TemplateComponent` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_تيمبلات_لانجواج` | `whatsapp_sdk.models.messages.TemplateLanguage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_تيمبلات_ميساج` | `whatsapp_sdk.models.messages.TemplateMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_دوكومينت_ميساج` | `whatsapp_sdk.models.messages.DocumentMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_دوكومينت_ميساج_فاليدات_ميديا_ساورك` | `whatsapp_sdk.models.messages.DocumentMessage.validate_media_source` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_ريكتيون_ميساج` | `whatsapp_sdk.models.messages.ReactionMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_ستيكير_ميساج` | `whatsapp_sdk.models.messages.StickerMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_ستيكير_ميساج_فاليدات_ميديا_ساورك` | `whatsapp_sdk.models.messages.StickerMessage.validate_media_source` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_سيكتيون` | `whatsapp_sdk.models.messages.Section` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_فيديو_ميساج` | `whatsapp_sdk.models.messages.VideoMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_فيديو_ميساج_فاليدات_ميديا_ساورك` | `whatsapp_sdk.models.messages.VideoMessage.validate_media_source` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_لوكاتيون_ميساج` | `whatsapp_sdk.models.messages.LocationMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_ميساج_ستاتوس` | `whatsapp_sdk.models.messages.MessageStatus` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_نص_ميساج` | `whatsapp_sdk.models.messages.TextMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_يماج_ميساج` | `whatsapp_sdk.models.messages.ImageMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_يماج_ميساج_فاليدات_ميديا_ساورك` | `whatsapp_sdk.models.messages.ImageMessage.validate_media_source` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_اكتيون` | `whatsapp_sdk.models.messages.InteractiveAction` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_بودي` | `whatsapp_sdk.models.messages.InteractiveBody` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_فوتير` | `whatsapp_sdk.models.messages.InteractiveFooter` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_ميساج` | `whatsapp_sdk.models.messages.InteractiveMessage` | دالة |
| `وهاتساب_سدك_موديلس_ميساجيس_ينتيراكتيف_هيدير` | `whatsapp_sdk.models.messages.InteractiveHeader` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_اوديو_ميساج` | `whatsapp_sdk.models.webhooks.WebhookAudioMessage` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_بوتون_ريبلي` | `whatsapp_sdk.models.webhooks.WebhookButtonReply` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_تشانج` | `whatsapp_sdk.models.webhooks.WebhookChange` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_دوكومينت_ميساج` | `whatsapp_sdk.models.webhooks.WebhookDocumentMessage` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ريكتيون_ميساج` | `whatsapp_sdk.models.webhooks.WebhookReactionMessage` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ستاتوس` | `whatsapp_sdk.models.webhooks.WebhookStatus` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ستيكير_ميساج` | `whatsapp_sdk.models.webhooks.WebhookStickerMessage` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_فيديو_ميساج` | `whatsapp_sdk.models.webhooks.WebhookVideoMessage` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_فيريفيكاتيون` | `whatsapp_sdk.models.webhooks.WebhookVerification` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_قائمة_ريبلي` | `whatsapp_sdk.models.webhooks.WebhookListReply` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_قيمة` | `whatsapp_sdk.models.webhooks.WebhookValue` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_كونتاكت` | `whatsapp_sdk.models.webhooks.WebhookContact` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_كونتيكست` | `whatsapp_sdk.models.webhooks.WebhookContext` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_لوكاتيون_ميساج` | `whatsapp_sdk.models.webhooks.WebhookLocationMessage` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ميتاداتا` | `whatsapp_sdk.models.webhooks.WebhookMetadata` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ميساج` | `whatsapp_sdk.models.webhooks.WebhookMessage` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_نص_ميساج` | `whatsapp_sdk.models.webhooks.WebhookTextMessage` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_يفينت` | `whatsapp_sdk.models.webhooks.WebhookEvent` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_يماج_ميساج` | `whatsapp_sdk.models.webhooks.WebhookImageMessage` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ينتري` | `whatsapp_sdk.models.webhooks.WebhookEntry` | دالة |
| `وهاتساب_سدك_موديلس_ويبهوكس_ويبهوك_ينتيراكتيف_ميساج` | `whatsapp_sdk.models.webhooks.WebhookInteractiveMessage` | دالة |
| `وهاتساب_سدك_هتب_كلينت_HTTP_كلينت` | `whatsapp_sdk.http_client.HTTPClient` | دالة |
| `وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_أغلق` | `whatsapp_sdk.http_client.HTTPClient.close` | دالة |
| `وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_احذف` | `whatsapp_sdk.http_client.HTTPClient.delete` | دالة |
| `وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_بوست` | `whatsapp_sdk.http_client.HTTPClient.post` | دالة |
| `وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_جلب` | `whatsapp_sdk.http_client.HTTPClient.get` | دالة |
| `وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_دونلود_بيناري` | `whatsapp_sdk.http_client.HTTPClient.download_binary` | دالة |
| `وهاتساب_سدك_هتب_كلينت_HTTP_كلينت_وبلود_مولتيبارت` | `whatsapp_sdk.http_client.HTTPClient.upload_multipart` | دالة |
| `وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_API_خطأ` | `whatsapp_sdk.exceptions.WhatsAppAPIError` | دالة |
| `وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_إعداد_خطأ` | `whatsapp_sdk.exceptions.WhatsAppConfigError` | دالة |
| `وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_اوثينتيكاتيون_خطأ` | `whatsapp_sdk.exceptions.WhatsAppAuthenticationError` | دالة |
| `وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_خطأ` | `whatsapp_sdk.exceptions.WhatsAppError` | دالة |
| `وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_فاليداتيون_خطأ` | `whatsapp_sdk.exceptions.WhatsAppValidationError` | دالة |
| `وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_معدل_حد_خطأ` | `whatsapp_sdk.exceptions.WhatsAppRateLimitError` | دالة |
| `وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_مهلة_خطأ` | `whatsapp_sdk.exceptions.WhatsAppTimeoutError` | دالة |
| `وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_ميديا_خطأ` | `whatsapp_sdk.exceptions.WhatsAppMediaError` | دالة |
| `وهاتساب_سدك_يكسيبتيونس_وهاتس_اب_ويبهوك_خطأ` | `whatsapp_sdk.exceptions.WhatsAppWebhookError` | دالة |
| `وهاتساب_سدك_سيرفيسيس_تيمبلاتيس_TYPE_تشيكينج` | `whatsapp_sdk.services.templates.TYPE_CHECKING` | ثابت |
| `وهاتساب_سدك_سيرفيسيس_ميديا_TYPE_تشيكينج` | `whatsapp_sdk.services.media.TYPE_CHECKING` | ثابت |
| `وهاتساب_سدك_سيرفيسيس_ميساجيس_TYPE_تشيكينج` | `whatsapp_sdk.services.messages.TYPE_CHECKING` | ثابت |
| `وهاتساب_سدك_سيرفيسيس_ويبهوكس_TYPE_تشيكينج` | `whatsapp_sdk.services.webhooks.TYPE_CHECKING` | ثابت |
| `وهاتساب_سدك_هتب_كلينت_TYPE_تشيكينج` | `whatsapp_sdk.http_client.TYPE_CHECKING` | ثابت |
