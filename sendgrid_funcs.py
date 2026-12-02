"""مولّد تلقائياً — مكتبة sendgrid لـ APL.

إرسال البريد.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sendgrid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SENDGRID_FUNCS = {
    "سيند_غريد_أساس_ينتيرفاك_أساس_ينتيرفاك": "sendgrid.base_interface.BaseInterface",
    "سيند_غريد_أساس_ينتيرفاك_أساس_ينتيرفاك_ريسيت_ريكويست_هيديرس": "sendgrid.base_interface.BaseInterface.reset_request_headers",
    "سيند_غريد_أساس_ينتيرفاك_أساس_ينتيرفاك_سيند": "sendgrid.base_interface.BaseInterface.send",
    "سيند_غريد_أساس_ينتيرفاك_أساس_ينتيرفاك_ضبط_سيندجريد_بيانات_ريسيدينسي": "sendgrid.base_interface.BaseInterface.set_sendgrid_data_residency",
    "سيند_غريد_تويليو_يميل_تويليو_يميل_API_كلينت": "sendgrid.twilio_email.TwilioEmailAPIClient",
    "سيند_غريد_سيندجريد_سيند_جريد_API_كلينت": "sendgrid.sendgrid.SendGridAPIClient",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_إحصاءات": "sendgrid.helpers.stats.stats.Stats",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_إحصاءات_جلب": "sendgrid.helpers.stats.stats.Stats.get",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_سوبوسير": "sendgrid.helpers.stats.stats.Subuser",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_سوبوسير_إحصاءات": "sendgrid.helpers.stats.stats.SubuserStats",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_سوبوسير_إحصاءات_أضف_سوبوسير": "sendgrid.helpers.stats.stats.SubuserStats.add_subuser",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_سوبوسير_إحصاءات_جلب": "sendgrid.helpers.stats.stats.SubuserStats.get",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_سوبوسير_جلب": "sendgrid.helpers.stats.stats.Subuser.get",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_كاتيجوري": "sendgrid.helpers.stats.stats.Category",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_كاتيجوري_إحصاءات": "sendgrid.helpers.stats.stats.CategoryStats",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_كاتيجوري_إحصاءات_أضف_كاتيجوري": "sendgrid.helpers.stats.stats.CategoryStats.add_category",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_كاتيجوري_إحصاءات_جلب": "sendgrid.helpers.stats.stats.CategoryStats.get",
    "سيند_غريد_هيلبيرس_إحصاءات_إحصاءات_كاتيجوري_جلب": "sendgrid.helpers.stats.stats.Category.get",
    "سيند_غريد_هيلبيرس_ميل_إلى_يميل_إلى": "sendgrid.helpers.mail.to_email.To",
    "سيند_غريد_هيلبيرس_ميل_اتاتشمينت_اتاتشمينت": "sendgrid.helpers.mail.attachment.Attachment",
    "سيند_غريد_هيلبيرس_ميل_اتاتشمينت_اتاتشمينت_جلب": "sendgrid.helpers.mail.attachment.Attachment.get",
    "سيند_غريد_هيلبيرس_ميل_اسم_اسم": "sendgrid.helpers.mail.asm.Asm",
    "سيند_غريد_هيلبيرس_ميل_اسم_اسم_جلب": "sendgrid.helpers.mail.asm.Asm.get",
    "سيند_غريد_هيلبيرس_ميل_افتح_تراكينج_افتح_تراكينج": "sendgrid.helpers.mail.open_tracking.OpenTracking",
    "سيند_غريد_هيلبيرس_ميل_افتح_تراكينج_افتح_تراكينج_جلب": "sendgrid.helpers.mail.open_tracking.OpenTracking.get",
    "سيند_غريد_هيلبيرس_ميل_افتح_تراكينج_سوبستيتوتيون_تاج_افتح_تراكينج_سوبستيتوتيون_تاج": "sendgrid.helpers.mail.open_tracking_substitution_tag.OpenTrackingSubstitutionTag",
    "سيند_غريد_هيلبيرس_ميل_افتح_تراكينج_سوبستيتوتيون_تاج_افتح_تراكينج_سوبستيتوتيون_تاج_جلب": "sendgrid.helpers.mail.open_tracking_substitution_tag.OpenTrackingSubstitutionTag.get",
    "سيند_غريد_هيلبيرس_ميل_امب_هتمل_كونتينت_امب_هتمل_كونتينت": "sendgrid.helpers.mail.amp_html_content.AmpHtmlContent",
    "سيند_غريد_هيلبيرس_ميل_امب_هتمل_كونتينت_امب_هتمل_كونتينت_جلب": "sendgrid.helpers.mail.amp_html_content.AmpHtmlContent.get",
    "سيند_غريد_هيلبيرس_ميل_باتش_يد_باتش_يد": "sendgrid.helpers.mail.batch_id.BatchId",
    "سيند_غريد_هيلبيرس_ميل_باتش_يد_باتش_يد_جلب": "sendgrid.helpers.mail.batch_id.BatchId.get",
    "سيند_غريد_هيلبيرس_ميل_بك_سيتينجس_بك_سيتينجس": "sendgrid.helpers.mail.bcc_settings.BccSettings",
    "سيند_غريد_هيلبيرس_ميل_بك_سيتينجس_بك_سيتينجس_جلب": "sendgrid.helpers.mail.bcc_settings.BccSettings.get",
    "سيند_غريد_هيلبيرس_ميل_بك_سيتينجس_يميل_بك_سيتينجس_يميل": "sendgrid.helpers.mail.bcc_settings_email.BccSettingsEmail",
    "سيند_غريد_هيلبيرس_ميل_بك_سيتينجس_يميل_بك_سيتينجس_يميل_جلب": "sendgrid.helpers.mail.bcc_settings_email.BccSettingsEmail.get",
    "سيند_غريد_هيلبيرس_ميل_بك_يميل_بك": "sendgrid.helpers.mail.bcc_email.Bcc",
    "سيند_غريد_هيلبيرس_ميل_بلين_نص_كونتينت_بلين_نص_كونتينت": "sendgrid.helpers.mail.plain_text_content.PlainTextContent",
    "سيند_غريد_هيلبيرس_ميل_بلين_نص_كونتينت_بلين_نص_كونتينت_جلب": "sendgrid.helpers.mail.plain_text_content.PlainTextContent.get",
    "سيند_غريد_هيلبيرس_ميل_بيباس_باونك_ماناجيمينت_بيباس_باونك_ماناجيمينت": "sendgrid.helpers.mail.bypass_bounce_management.BypassBounceManagement",
    "سيند_غريد_هيلبيرس_ميل_بيباس_باونك_ماناجيمينت_بيباس_باونك_ماناجيمينت_جلب": "sendgrid.helpers.mail.bypass_bounce_management.BypassBounceManagement.get",
    "سيند_غريد_هيلبيرس_ميل_بيباس_سبام_ماناجيمينت_بيباس_سبام_ماناجيمينت": "sendgrid.helpers.mail.bypass_spam_management.BypassSpamManagement",
    "سيند_غريد_هيلبيرس_ميل_بيباس_سبام_ماناجيمينت_بيباس_سبام_ماناجيمينت_جلب": "sendgrid.helpers.mail.bypass_spam_management.BypassSpamManagement.get",
    "سيند_غريد_هيلبيرس_ميل_بيباس_قائمة_ماناجيمينت_بيباس_قائمة_ماناجيمينت": "sendgrid.helpers.mail.bypass_list_management.BypassListManagement",
    "سيند_غريد_هيلبيرس_ميل_بيباس_قائمة_ماناجيمينت_بيباس_قائمة_ماناجيمينت_جلب": "sendgrid.helpers.mail.bypass_list_management.BypassListManagement.get",
    "سيند_غريد_هيلبيرس_ميل_بيباس_ونسوبسكريب_ماناجيمينت_بيباس_ونسوبسكريب_ماناجيمينت": "sendgrid.helpers.mail.bypass_unsubscribe_management.BypassUnsubscribeManagement",
    "سيند_غريد_هيلبيرس_ميل_بيباس_ونسوبسكريب_ماناجيمينت_بيباس_ونسوبسكريب_ماناجيمينت_جلب": "sendgrid.helpers.mail.bypass_unsubscribe_management.BypassUnsubscribeManagement.get",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون": "sendgrid.helpers.mail.personalization.Personalization",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون_أضف_إلى": "sendgrid.helpers.mail.personalization.Personalization.add_to",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون_أضف_بك": "sendgrid.helpers.mail.personalization.Personalization.add_bcc",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون_أضف_سوبستيتوتيون": "sendgrid.helpers.mail.personalization.Personalization.add_substitution",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون_أضف_ك": "sendgrid.helpers.mail.personalization.Personalization.add_cc",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون_أضف_كوستوم_ارج": "sendgrid.helpers.mail.personalization.Personalization.add_custom_arg",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون_أضف_هيدير": "sendgrid.helpers.mail.personalization.Personalization.add_header",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون_أضف_يميل": "sendgrid.helpers.mail.personalization.Personalization.add_email",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون_جلب": "sendgrid.helpers.mail.personalization.Personalization.get",
    "سيند_غريد_هيلبيرس_ميل_بيرسوناليزاتيون_بيرسوناليزاتيون_ضبط_فروم": "sendgrid.helpers.mail.personalization.Personalization.set_from",
    "سيند_غريد_هيلبيرس_ميل_تراكينج_سيتينجس_تراكينج_سيتينجس": "sendgrid.helpers.mail.tracking_settings.TrackingSettings",
    "سيند_غريد_هيلبيرس_ميل_تراكينج_سيتينجس_تراكينج_سيتينجس_جلب": "sendgrid.helpers.mail.tracking_settings.TrackingSettings.get",
    "سيند_غريد_هيلبيرس_ميل_تيمبلات_يد_تيمبلات_يد": "sendgrid.helpers.mail.template_id.TemplateId",
    "سيند_غريد_هيلبيرس_ميل_تيمبلات_يد_تيمبلات_يد_جلب": "sendgrid.helpers.mail.template_id.TemplateId.get",
    "سيند_غريد_هيلبيرس_ميل_جاناليتيكس_جاناليتيكس": "sendgrid.helpers.mail.ganalytics.Ganalytics",
    "سيند_غريد_هيلبيرس_ميل_جاناليتيكس_جاناليتيكس_جلب": "sendgrid.helpers.mail.ganalytics.Ganalytics.get",
    "سيند_غريد_هيلبيرس_ميل_جراوبس_إلى_ديسبلي_جراوبس_إلى_ديسبلي": "sendgrid.helpers.mail.groups_to_display.GroupsToDisplay",
    "سيند_غريد_هيلبيرس_ميل_جراوبس_إلى_ديسبلي_جراوبس_إلى_ديسبلي_جلب": "sendgrid.helpers.mail.groups_to_display.GroupsToDisplay.get",
    "سيند_غريد_هيلبيرس_ميل_جمّع_يد_جمّع_يد": "sendgrid.helpers.mail.group_id.GroupId",
    "سيند_غريد_هيلبيرس_ميل_جمّع_يد_جمّع_يد_جلب": "sendgrid.helpers.mail.group_id.GroupId.get",
    "سيند_غريد_هيلبيرس_ميل_ديسبوسيتيون_ديسبوسيتيون": "sendgrid.helpers.mail.disposition.Disposition",
    "سيند_غريد_هيلبيرس_ميل_ديسبوسيتيون_ديسبوسيتيون_جلب": "sendgrid.helpers.mail.disposition.Disposition.get",
    "سيند_غريد_هيلبيرس_ميل_ديناميك_تيمبلات_بيانات_ديناميك_تيمبلات_بيانات": "sendgrid.helpers.mail.dynamic_template_data.DynamicTemplateData",
    "سيند_غريد_هيلبيرس_ميل_ديناميك_تيمبلات_بيانات_ديناميك_تيمبلات_بيانات_جلب": "sendgrid.helpers.mail.dynamic_template_data.DynamicTemplateData.get",
    "سيند_غريد_هيلبيرس_ميل_ريبلي_إلى_ريبلي_إلى": "sendgrid.helpers.mail.reply_to.ReplyTo",
    "سيند_غريد_هيلبيرس_ميل_ساندبوكس_نمط_ساند_بوكس_نمط": "sendgrid.helpers.mail.sandbox_mode.SandBoxMode",
    "سيند_غريد_هيلبيرس_ميل_ساندبوكس_نمط_ساند_بوكس_نمط_جلب": "sendgrid.helpers.mail.sandbox_mode.SandBoxMode.get",
    "سيند_غريد_هيلبيرس_ميل_سبام_تشيك_سبام_تشيك": "sendgrid.helpers.mail.spam_check.SpamCheck",
    "سيند_غريد_هيلبيرس_ميل_سبام_تشيك_سبام_تشيك_جلب": "sendgrid.helpers.mail.spam_check.SpamCheck.get",
    "سيند_غريد_هيلبيرس_ميل_سبام_ثريشولد_سبام_ثريشولد": "sendgrid.helpers.mail.spam_threshold.SpamThreshold",
    "سيند_غريد_هيلبيرس_ميل_سبام_ثريشولد_سبام_ثريشولد_جلب": "sendgrid.helpers.mail.spam_threshold.SpamThreshold.get",
    "سيند_غريد_هيلبيرس_ميل_سبام_ورل_سبام_ورل": "sendgrid.helpers.mail.spam_url.SpamUrl",
    "سيند_غريد_هيلبيرس_ميل_سبام_ورل_سبام_ورل_جلب": "sendgrid.helpers.mail.spam_url.SpamUrl.get",
    "سيند_غريد_هيلبيرس_ميل_سوبجيكت_سوبجيكت": "sendgrid.helpers.mail.subject.Subject",
    "سيند_غريد_هيلبيرس_ميل_سوبجيكت_سوبجيكت_جلب": "sendgrid.helpers.mail.subject.Subject.get",
    "سيند_غريد_هيلبيرس_ميل_سوبستيتوتيون_سوبستيتوتيون": "sendgrid.helpers.mail.substitution.Substitution",
    "سيند_غريد_هيلبيرس_ميل_سوبستيتوتيون_سوبستيتوتيون_جلب": "sendgrid.helpers.mail.substitution.Substitution.get",
    "سيند_غريد_هيلبيرس_ميل_سوبسكريبتيون_تراكينج_سوبسكريبتيون_تراكينج": "sendgrid.helpers.mail.subscription_tracking.SubscriptionTracking",
    "سيند_غريد_هيلبيرس_ميل_سوبسكريبتيون_تراكينج_سوبسكريبتيون_تراكينج_جلب": "sendgrid.helpers.mail.subscription_tracking.SubscriptionTracking.get",
    "سيند_غريد_هيلبيرس_ميل_سوبسكريبتيون_سوبستيتوتيون_تاج_سوبسكريبتيون_سوبستيتوتيون_تاج": "sendgrid.helpers.mail.subscription_substitution_tag.SubscriptionSubstitutionTag",
    "سيند_غريد_هيلبيرس_ميل_سوبسكريبتيون_سوبستيتوتيون_تاج_سوبسكريبتيون_سوبستيتوتيون_تاج_جلب": "sendgrid.helpers.mail.subscription_substitution_tag.SubscriptionSubstitutionTag.get",
    "سيند_غريد_هيلبيرس_ميل_سوبسكريبتيون_نص_سوبسكريبتيون_نص": "sendgrid.helpers.mail.subscription_text.SubscriptionText",
    "سيند_غريد_هيلبيرس_ميل_سوبسكريبتيون_نص_سوبسكريبتيون_نص_جلب": "sendgrid.helpers.mail.subscription_text.SubscriptionText.get",
    "سيند_غريد_هيلبيرس_ميل_سوبسكريبتيون_هتمل_سوبسكريبتيون_هتمل": "sendgrid.helpers.mail.subscription_html.SubscriptionHtml",
    "سيند_غريد_هيلبيرس_ميل_سوبسكريبتيون_هتمل_سوبسكريبتيون_هتمل_جلب": "sendgrid.helpers.mail.subscription_html.SubscriptionHtml.get",
    "سيند_غريد_هيلبيرس_ميل_سيكتيون_سيكتيون": "sendgrid.helpers.mail.section.Section",
    "سيند_غريد_هيلبيرس_ميل_سيكتيون_سيكتيون_جلب": "sendgrid.helpers.mail.section.Section.get",
    "سيند_غريد_هيلبيرس_ميل_سيند_عند_سيند_عند": "sendgrid.helpers.mail.send_at.SendAt",
    "سيند_غريد_هيلبيرس_ميل_سيند_عند_سيند_عند_جلب": "sendgrid.helpers.mail.send_at.SendAt.get",
    "سيند_غريد_هيلبيرس_ميل_فاليداتورس_فاليدات_ابي_مفتاح": "sendgrid.helpers.mail.validators.ValidateApiKey",
    "سيند_غريد_هيلبيرس_ميل_فاليداتورس_فاليدات_ابي_مفتاح_فاليدات_ميساج_قاموس": "sendgrid.helpers.mail.validators.ValidateApiKey.validate_message_dict",
    "سيند_غريد_هيلبيرس_ميل_فاليداتورس_فاليدات_ابي_مفتاح_فاليدات_ميساج_نص": "sendgrid.helpers.mail.validators.ValidateApiKey.validate_message_text",
    "سيند_غريد_هيلبيرس_ميل_فروم_يميل_فروم": "sendgrid.helpers.mail.from_email.From",
    "سيند_غريد_هيلبيرس_ميل_فوتير_سيتينجس_فوتير_سيتينجس": "sendgrid.helpers.mail.footer_settings.FooterSettings",
    "سيند_غريد_هيلبيرس_ميل_فوتير_سيتينجس_فوتير_سيتينجس_جلب": "sendgrid.helpers.mail.footer_settings.FooterSettings.get",
    "سيند_غريد_هيلبيرس_ميل_فوتير_نص_فوتير_نص": "sendgrid.helpers.mail.footer_text.FooterText",
    "سيند_غريد_هيلبيرس_ميل_فوتير_نص_فوتير_نص_جلب": "sendgrid.helpers.mail.footer_text.FooterText.get",
    "سيند_غريد_هيلبيرس_ميل_فوتير_هتمل_فوتير_هتمل": "sendgrid.helpers.mail.footer_html.FooterHtml",
    "سيند_غريد_هيلبيرس_ميل_فوتير_هتمل_فوتير_هتمل_جلب": "sendgrid.helpers.mail.footer_html.FooterHtml.get",
    "سيند_غريد_هيلبيرس_ميل_ك_يميل_ك": "sendgrid.helpers.mail.cc_email.Cc",
    "سيند_غريد_هيلبيرس_ميل_كاتيجوري_كاتيجوري": "sendgrid.helpers.mail.category.Category",
    "سيند_غريد_هيلبيرس_ميل_كاتيجوري_كاتيجوري_جلب": "sendgrid.helpers.mail.category.Category.get",
    "سيند_غريد_هيلبيرس_ميل_كليك_تراكينج_كليك_تراكينج": "sendgrid.helpers.mail.click_tracking.ClickTracking",
    "سيند_غريد_هيلبيرس_ميل_كليك_تراكينج_كليك_تراكينج_جلب": "sendgrid.helpers.mail.click_tracking.ClickTracking.get",
    "سيند_غريد_هيلبيرس_ميل_كوستوم_ارج_كوستوم_ارج": "sendgrid.helpers.mail.custom_arg.CustomArg",
    "سيند_غريد_هيلبيرس_ميل_كوستوم_ارج_كوستوم_ارج_جلب": "sendgrid.helpers.mail.custom_arg.CustomArg.get",
    "سيند_غريد_هيلبيرس_ميل_كونتينت_كونتينت": "sendgrid.helpers.mail.content.Content",
    "سيند_غريد_هيلبيرس_ميل_كونتينت_كونتينت_جلب": "sendgrid.helpers.mail.content.Content.get",
    "سيند_غريد_هيلبيرس_ميل_كونتينت_يد_كونتينت_يد": "sendgrid.helpers.mail.content_id.ContentId",
    "سيند_غريد_هيلبيرس_ميل_كونتينت_يد_كونتينت_يد_جلب": "sendgrid.helpers.mail.content_id.ContentId.get",
    "سيند_غريد_هيلبيرس_ميل_ملف_اسم_ملف_اسم": "sendgrid.helpers.mail.file_name.FileName",
    "سيند_غريد_هيلبيرس_ميل_ملف_اسم_ملف_اسم_جلب": "sendgrid.helpers.mail.file_name.FileName.get",
    "سيند_غريد_هيلبيرس_ميل_ملف_كونتينت_ملف_كونتينت": "sendgrid.helpers.mail.file_content.FileContent",
    "سيند_غريد_هيلبيرس_ميل_ملف_كونتينت_ملف_كونتينت_جلب": "sendgrid.helpers.mail.file_content.FileContent.get",
    "سيند_غريد_هيلبيرس_ميل_ملف_نوع_ملف_نوع": "sendgrid.helpers.mail.file_type.FileType",
    "سيند_غريد_هيلبيرس_ميل_ملف_نوع_ملف_نوع_جلب": "sendgrid.helpers.mail.file_type.FileType.get",
    "سيند_غريد_هيلبيرس_ميل_ميل_سيتينجس_ميل_سيتينجس": "sendgrid.helpers.mail.mail_settings.MailSettings",
    "سيند_غريد_هيلبيرس_ميل_ميل_سيتينجس_ميل_سيتينجس_جلب": "sendgrid.helpers.mail.mail_settings.MailSettings.get",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل": "sendgrid.helpers.mail.mail.Mail",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_إلى": "sendgrid.helpers.mail.mail.Mail.add_to",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_اتاتشمينت": "sendgrid.helpers.mail.mail.Mail.add_attachment",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_بك": "sendgrid.helpers.mail.mail.Mail.add_bcc",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_بيرسوناليزاتيون": "sendgrid.helpers.mail.mail.Mail.add_personalization",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_سوبستيتوتيون": "sendgrid.helpers.mail.mail.Mail.add_substitution",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_سيكتيون": "sendgrid.helpers.mail.mail.Mail.add_section",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_ك": "sendgrid.helpers.mail.mail.Mail.add_cc",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_كاتيجوري": "sendgrid.helpers.mail.mail.Mail.add_category",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_كوستوم_ارج": "sendgrid.helpers.mail.mail.Mail.add_custom_arg",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_كونتينت": "sendgrid.helpers.mail.mail.Mail.add_content",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_أضف_هيدير": "sendgrid.helpers.mail.mail.Mail.add_header",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_جلب": "sendgrid.helpers.mail.mail.Mail.get",
    "سيند_غريد_هيلبيرس_ميل_ميل_ميل_فروم_يميل_ميساج": "sendgrid.helpers.mail.mail.Mail.from_EmailMessage",
    "سيند_غريد_هيلبيرس_ميل_ميم_نوع_ميم_نوع": "sendgrid.helpers.mail.mime_type.MimeType",
    "سيند_غريد_هيلبيرس_ميل_هتمل_كونتينت_هتمل_كونتينت": "sendgrid.helpers.mail.html_content.HtmlContent",
    "سيند_غريد_هيلبيرس_ميل_هتمل_كونتينت_هتمل_كونتينت_جلب": "sendgrid.helpers.mail.html_content.HtmlContent.get",
    "سيند_غريد_هيلبيرس_ميل_هيدير_هيدير": "sendgrid.helpers.mail.header.Header",
    "سيند_غريد_هيلبيرس_ميل_هيدير_هيدير_جلب": "sendgrid.helpers.mail.header.Header.get",
    "سيند_غريد_هيلبيرس_ميل_وتم_تيرم_وتم_تيرم": "sendgrid.helpers.mail.utm_term.UtmTerm",
    "سيند_غريد_هيلبيرس_ميل_وتم_تيرم_وتم_تيرم_جلب": "sendgrid.helpers.mail.utm_term.UtmTerm.get",
    "سيند_غريد_هيلبيرس_ميل_وتم_ساورك_وتم_ساورك": "sendgrid.helpers.mail.utm_source.UtmSource",
    "سيند_غريد_هيلبيرس_ميل_وتم_ساورك_وتم_ساورك_جلب": "sendgrid.helpers.mail.utm_source.UtmSource.get",
    "سيند_غريد_هيلبيرس_ميل_وتم_كامبيجن_وتم_كامبيجن": "sendgrid.helpers.mail.utm_campaign.UtmCampaign",
    "سيند_غريد_هيلبيرس_ميل_وتم_كامبيجن_وتم_كامبيجن_جلب": "sendgrid.helpers.mail.utm_campaign.UtmCampaign.get",
    "سيند_غريد_هيلبيرس_ميل_وتم_كونتينت_وتم_كونتينت": "sendgrid.helpers.mail.utm_content.UtmContent",
    "سيند_غريد_هيلبيرس_ميل_وتم_كونتينت_وتم_كونتينت_جلب": "sendgrid.helpers.mail.utm_content.UtmContent.get",
    "سيند_غريد_هيلبيرس_ميل_وتم_ميديوم_وتم_ميديوم": "sendgrid.helpers.mail.utm_medium.UtmMedium",
    "سيند_غريد_هيلبيرس_ميل_وتم_ميديوم_وتم_ميديوم_جلب": "sendgrid.helpers.mail.utm_medium.UtmMedium.get",
    "سيند_غريد_هيلبيرس_ميل_يب_بول_اسم_يب_بول_اسم": "sendgrid.helpers.mail.ip_pool_name.IpPoolName",
    "سيند_غريد_هيلبيرس_ميل_يب_بول_اسم_يب_بول_اسم_جلب": "sendgrid.helpers.mail.ip_pool_name.IpPoolName.get",
    "سيند_غريد_هيلبيرس_ميل_يكسيبتيونس_ابي_مفتاح_ينكلوديد_استثناء": "sendgrid.helpers.mail.exceptions.ApiKeyIncludedException",
    "سيند_غريد_هيلبيرس_ميل_يكسيبتيونس_سيند_جريد_استثناء": "sendgrid.helpers.mail.exceptions.SendGridException",
    "سيند_غريد_هيلبيرس_ميل_يميل_يميل": "sendgrid.helpers.mail.email.Email",
    "سيند_غريد_هيلبيرس_ميل_يميل_يميل_بارس_يميل": "sendgrid.helpers.mail.email.Email.parse_email",
    "سيند_غريد_هيلبيرس_ميل_يميل_يميل_جلب": "sendgrid.helpers.mail.email.Email.get",
    "سيند_غريد_هيلبيرس_يفينتويبهوك_يفينت_ويبهوك": "sendgrid.helpers.eventwebhook.EventWebhook",
    "سيند_غريد_هيلبيرس_يفينتويبهوك_يفينت_ويبهوك_فيريفي_سيجناتور": "sendgrid.helpers.eventwebhook.EventWebhook.verify_signature",
    "سيند_غريد_هيلبيرس_يفينتويبهوك_يفينت_ويبهوك_كونفيرت_بوبليك_مفتاح_إلى_يكدسا": "sendgrid.helpers.eventwebhook.EventWebhook.convert_public_key_to_ecdsa",
    "سيند_غريد_هيلبيرس_يفينتويبهوك_يفينتويبهوك_هيدير_يفينت_ويبهوك_هيدير": "sendgrid.helpers.eventwebhook.eventwebhook_header.EventWebhookHeader",
    "سيند_غريد_هيلبيرس_ينباوند_إعداد_إعداد": "sendgrid.helpers.inbound.config.Config",
    "سيند_غريد_هيلبيرس_ينباوند_إعداد_إعداد_ينيت_ينفيرونمينت": "sendgrid.helpers.inbound.config.Config.init_environment",
    "سيند_غريد_هيلبيرس_ينباوند_اب_فهرس": "sendgrid.helpers.inbound.app.index",
    "سيند_غريد_هيلبيرس_ينباوند_اب_ينباوند_بارس": "sendgrid.helpers.inbound.app.inbound_parse",
    "سيند_غريد_هيلبيرس_ينباوند_بارس_بارس": "sendgrid.helpers.inbound.parse.Parse",
    "سيند_غريد_هيلبيرس_ينباوند_بارس_بارس_اتاتشمينتس": "sendgrid.helpers.inbound.parse.Parse.attachments",
    "سيند_غريد_هيلبيرس_ينباوند_بارس_بارس_جلب_راو_يميل": "sendgrid.helpers.inbound.parse.Parse.get_raw_email",
    "سيند_غريد_هيلبيرس_ينباوند_بارس_بارس_مفتاح_قيم": "sendgrid.helpers.inbound.parse.Parse.key_values",
    "سيند_غريد_هيلبيرس_ينباوند_سيند_سيند": "sendgrid.helpers.inbound.send.Send",
    "سيند_غريد_هيلبيرس_ينباوند_سيند_سيند_تيست_بيلود": "sendgrid.helpers.inbound.send.Send.test_payload",
    "سيند_غريد_هيلبيرس_ينباوند_سيند_مين": "sendgrid.helpers.inbound.send.main",
    "سيند_غريد_هيلبيرس_يندبوينتس_يب_وناسيجنيد_فورمات_ريت": "sendgrid.helpers.endpoints.ip.unassigned.format_ret",
    "سيند_غريد_هيلبيرس_يندبوينتس_يب_وناسيجنيد_وناسيجنيد": "sendgrid.helpers.endpoints.ip.unassigned.unassigned",
}

SENDGRID_CONSTS = {
    "سيند_غريد_هيلبيرس_يفينتويبهوك_يفينتويبهوك_هيدير_يفينت_ويبهوك_هيدير_تيميستامب": "sendgrid.helpers.eventwebhook.eventwebhook_header.EventWebhookHeader.TIMESTAMP",
    "سيند_غريد_هيلبيرس_يفينتويبهوك_يفينتويبهوك_هيدير_يفينت_ويبهوك_هيدير_سيجناتور": "sendgrid.helpers.eventwebhook.eventwebhook_header.EventWebhookHeader.SIGNATURE",
}

IMPORT_MODULES = ['sendgrid', 'sendgrid.base_interface', 'sendgrid.helpers.endpoints.ip.unassigned', 'sendgrid.helpers.eventwebhook', 'sendgrid.helpers.eventwebhook.eventwebhook_header', 'sendgrid.helpers.inbound.app', 'sendgrid.helpers.inbound.config', 'sendgrid.helpers.inbound.parse', 'sendgrid.helpers.inbound.send', 'sendgrid.helpers.mail.amp_html_content', 'sendgrid.helpers.mail.asm', 'sendgrid.helpers.mail.attachment', 'sendgrid.helpers.mail.batch_id', 'sendgrid.helpers.mail.bcc_email', 'sendgrid.helpers.mail.bcc_settings', 'sendgrid.helpers.mail.bcc_settings_email', 'sendgrid.helpers.mail.bypass_bounce_management', 'sendgrid.helpers.mail.bypass_list_management', 'sendgrid.helpers.mail.bypass_spam_management', 'sendgrid.helpers.mail.bypass_unsubscribe_management', 'sendgrid.helpers.mail.category', 'sendgrid.helpers.mail.cc_email', 'sendgrid.helpers.mail.click_tracking', 'sendgrid.helpers.mail.content', 'sendgrid.helpers.mail.content_id', 'sendgrid.helpers.mail.custom_arg', 'sendgrid.helpers.mail.disposition', 'sendgrid.helpers.mail.dynamic_template_data', 'sendgrid.helpers.mail.email', 'sendgrid.helpers.mail.exceptions', 'sendgrid.helpers.mail.file_content', 'sendgrid.helpers.mail.file_name', 'sendgrid.helpers.mail.file_type', 'sendgrid.helpers.mail.footer_html', 'sendgrid.helpers.mail.footer_settings', 'sendgrid.helpers.mail.footer_text', 'sendgrid.helpers.mail.from_email', 'sendgrid.helpers.mail.ganalytics', 'sendgrid.helpers.mail.group_id', 'sendgrid.helpers.mail.groups_to_display', 'sendgrid.helpers.mail.header', 'sendgrid.helpers.mail.html_content', 'sendgrid.helpers.mail.ip_pool_name', 'sendgrid.helpers.mail.mail', 'sendgrid.helpers.mail.mail_settings', 'sendgrid.helpers.mail.mime_type', 'sendgrid.helpers.mail.open_tracking', 'sendgrid.helpers.mail.open_tracking_substitution_tag', 'sendgrid.helpers.mail.personalization', 'sendgrid.helpers.mail.plain_text_content', 'sendgrid.helpers.mail.reply_to', 'sendgrid.helpers.mail.sandbox_mode', 'sendgrid.helpers.mail.section', 'sendgrid.helpers.mail.send_at', 'sendgrid.helpers.mail.spam_check', 'sendgrid.helpers.mail.spam_threshold', 'sendgrid.helpers.mail.spam_url', 'sendgrid.helpers.mail.subject', 'sendgrid.helpers.mail.subscription_html', 'sendgrid.helpers.mail.subscription_substitution_tag', 'sendgrid.helpers.mail.subscription_text', 'sendgrid.helpers.mail.subscription_tracking', 'sendgrid.helpers.mail.substitution', 'sendgrid.helpers.mail.template_id', 'sendgrid.helpers.mail.to_email', 'sendgrid.helpers.mail.tracking_settings', 'sendgrid.helpers.mail.utm_campaign', 'sendgrid.helpers.mail.utm_content', 'sendgrid.helpers.mail.utm_medium', 'sendgrid.helpers.mail.utm_source', 'sendgrid.helpers.mail.utm_term', 'sendgrid.helpers.mail.validators', 'sendgrid.helpers.stats.stats', 'sendgrid.sendgrid', 'sendgrid.twilio_email']
IMPORT_CHECK = r"(?<![\w.])(?:sendgrid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SENDGRID_HELP = [
    "# sendgrid - إرسال البريد",
]

_SENDGRID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sendgrid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SENDGRID_CONSTS:
        return SENDGRID_CONSTS[word]
    if word in SENDGRID_FUNCS:
        return SENDGRID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SENDGRID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SENDGRID_TOKEN.sub(_sendgrid_replace, text)
