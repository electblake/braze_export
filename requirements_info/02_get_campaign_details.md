# Braze Documentation Snapshot

- Source: https://www.braze.com/docs/api/endpoints/export/campaigns/get_campaign_details
- Retrieved At (UTC): 2026-02-27T18:48:14.557554+00:00
- Converter: Microsoft MarkItDown

---

[Skip to content](#content_start)

[![Braze](/docs/assets/img/logos/braze-logo-white.svg)](/docs/)
[![Braze](/docs/assets/img/logos/braze-logo-monogram-purple.svg)](/docs/)

* [User Guide](/docs/user_guide/introduction/)
* [Developer Guide](/docs/developer_guide/home/)
* [API](/docs/api/home/)
* [Technology Partners](/docs/partners/home/)
* [What's New](/docs/releases/home/)
* + *‍*

    EN
    DE
    ES
    FR
    JA
    KO
    PT-BR

*‍*

EN
DE
ES
FR
JA
KO
PT-BR

* API

  [Home](/docs/)[User Guide](/docs/user_guide/introduction/)[Developer Guide](/docs/developer_guide/home/)[API](/docs/api/home/)[Technology Partners](/docs/partners/home/)[What's New](/docs/releases/home/)

  ---

  [braze.com](https://www.braze.com)

[braze.com](https://braze.com)

[Home](/docs/api/home/)

[Endpoints](#nav_top_endpoints)

[[Catalogs](/docs/api/endpoints/catalogs/)](#nav_top_endpoints_catalogs)

[Catalog management](#nav_top_endpoints_catalogs_catalogmanagement)

[Synchronous](#nav_top_endpoints_catalogs_catalogmanagement_synchronous)

[DELETE: Delete catalog](/docs/api/endpoints/catalogs/catalog_management/synchronous/delete_catalog/)

[GET: List catalogs](/docs/api/endpoints/catalogs/catalog_management/synchronous/get_list_catalogs/)

[POST: Create catalog](/docs/api/endpoints/catalogs/catalog_management/synchronous/post_create_catalog/)

[Catalog items](#nav_top_endpoints_catalogs_catalogitems)

[Asynchronous](#nav_top_endpoints_catalogs_catalogitems_asynchronous)

[DELETE: Delete multiple catalog items](/docs/api/endpoints/catalogs/catalog_items/asynchronous/delete_catalog_items_bulk/)

[PATCH: Edit multiple catalog items](/docs/api/endpoints/catalogs/catalog_items/asynchronous/patch_catalog_items_bulk/)

[POST: Create multiple catalog items](/docs/api/endpoints/catalogs/catalog_items/asynchronous/post_create_catalog_items_bulk/)

[PUT: Replace multiple catalog items](/docs/api/endpoints/catalogs/catalog_items/asynchronous/put_update_catalog_items/)

[Synchronous](#nav_top_endpoints_catalogs_catalogitems_synchronous)

[DELETE: Delete catalog item](/docs/api/endpoints/catalogs/catalog_items/synchronous/delete_catalog_item/)

[GET: List catalog item details](/docs/api/endpoints/catalogs/catalog_items/synchronous/get_catalog_item_details/)

[GET: List multiple catalog item details](/docs/api/endpoints/catalogs/catalog_items/synchronous/get_catalog_items_details_bulk/)

[PATCH: Edit catalog item](/docs/api/endpoints/catalogs/catalog_items/synchronous/patch_catalog_item/)

[POST: Create catalog item](/docs/api/endpoints/catalogs/catalog_items/synchronous/post_create_catalog_item/)

[PUT: Replace catalog item](/docs/api/endpoints/catalogs/catalog_items/synchronous/put_update_catalog_item/)

[Catalog fields](#nav_top_endpoints_catalogs_catalogfields)

[Asynchronous](#nav_top_endpoints_catalogs_catalogfields_asynchronous)

[DELETE: Delete catalog field](/docs/api/endpoints/catalogs/catalog_fields/asynchronous/delete_catalog_field/)

[POST: Create catalog fields](/docs/api/endpoints/catalogs/catalog_fields/asynchronous/post_create_catalog_fields/)

[Catalog selections](#nav_top_endpoints_catalogs_catalogselections)

[Asynchronous](#nav_top_endpoints_catalogs_catalogselections_asynchronous)

[DELETE: Delete catalog selection](/docs/api/endpoints/catalogs/catalog_selections/asynchronous/delete_catalog_selection/)

[POST: Create catalog selection](/docs/api/endpoints/catalogs/catalog_selections/asynchronous/post_create_catalog_selections/)

[[Cloud data ingestion](/docs/api/endpoints/cdi/)](#nav_top_endpoints_cdi)

[GET: List integrations](/docs/api/endpoints/cdi/get_integration_list/)

[GET: List job sync status](/docs/api/endpoints/cdi/get_job_sync_status/)

[POST: Trigger sync](/docs/api/endpoints/cdi/post_job_sync/)

[[Email lists & addresses](/docs/api/endpoints/email/)](#nav_top_endpoints_email)

[GET: Query hard bounced emails](/docs/api/endpoints/email/get_list_hard_bounces/)

[GET: Query list of unsubscribed email addresses](/docs/api/endpoints/email/get_query_unsubscribed_email_addresses/)

[POST: Change email subscription status](/docs/api/endpoints/email/post_email_subscription_status/)

[POST: Remove hard bounced emails](/docs/api/endpoints/email/post_remove_hard_bounces/)

[POST: Remove email addresses from spam list](/docs/api/endpoints/email/post_remove_spam/)

[POST: Blocklist emails](/docs/api/endpoints/email/post_blocklist/)

[POST: Blacklist emails](/docs/api/endpoints/email/post_blacklist/)

[[Export](/docs/api/endpoints/export/)](#nav_top_endpoints_export)

[Campaigns](#nav_top_endpoints_export_campaigns)

[GET: Export campaign analytics](/docs/api/endpoints/export/campaigns/get_campaign_analytics/)

GET: Export campaign details

[GET: Export campaigns list](/docs/api/endpoints/export/campaigns/get_campaigns/)

[GET: Export send analytics](/docs/api/endpoints/export/campaigns/get_send_analytics/)

[Canvas](#nav_top_endpoints_export_canvas)

[GET: Export Canvas data series analytics](/docs/api/endpoints/export/canvas/get_canvas_analytics/)

[GET: Export Canvas data summary analytics](/docs/api/endpoints/export/canvas/get_canvas_analytics_summary/)

[GET: Export Canvas details](/docs/api/endpoints/export/canvas/get_canvas_details/)

[GET: Export Canvas list](/docs/api/endpoints/export/canvas/get_canvases/)

[Custom events](#nav_top_endpoints_export_customevents)

[GET: Export custom events list](/docs/api/endpoints/export/custom_events/get_custom_events/)

[GET: Export custom events analytics](/docs/api/endpoints/export/custom_events/get_custom_events_analytics/)

[GET: Export custom events](/docs/api/endpoints/export/custom_events/get_custom_events_data/)

[KPIs](#nav_top_endpoints_export_kpi)

[GET: Export daily new users by date](/docs/api/endpoints/export/kpi/get_kpi_daily_new_users_date/)

[GET: Export daily active users by date](/docs/api/endpoints/export/kpi/get_kpi_dau_date/)

[GET: Export monthly active users for last 30 days](/docs/api/endpoints/export/kpi/get_kpi_mau_30_days/)

[GET: Export KPIs for daily app uninstalls by date](/docs/api/endpoints/export/kpi/get_kpi_uninstalls_date/)

[Purchases](#nav_top_endpoints_export_purchases)

[GET: Export product IDs](/docs/api/endpoints/export/purchases/get_list_product_id/)

[GET: Export revenue data](/docs/api/endpoints/export/purchases/get_revenue_series/)

[GET: Export number of purchases](/docs/api/endpoints/export/purchases/get_number_of_purchases/)

[Segments](#nav_top_endpoints_export_segments)

[GET: Export segment list](/docs/api/endpoints/export/segments/get_segment/)

[GET: Export segment details](/docs/api/endpoints/export/segments/get_segment_details/)

[GET: Export segment analytics](/docs/api/endpoints/export/segments/get_segment_analytics/)

[POST: Cancel exports by segment](/docs/api/endpoints/export/segments/post_cancel_export/)

[Sessions](#nav_top_endpoints_export_sessions)

[GET: Export app sessions by time](/docs/api/endpoints/export/sessions/get_sessions_analytics/)

[User data](#nav_top_endpoints_export_userdata)

[POST: Export user profile by identifier](/docs/api/endpoints/export/user_data/post_users_identifier/)

[POST: Export user profile by segment](/docs/api/endpoints/export/user_data/post_users_segment/)

[POST: Export user profile by global control group](/docs/api/endpoints/export/user_data/post_users_global_control_group/)

[Custom attributes](#nav_top_endpoints_export_customattributes)

[GET: Export custom attributes](/docs/api/endpoints/export/custom_attributes/get_custom_attributes/)

[[Media Library](/docs/api/endpoints/media_library/)](#nav_top_endpoints_medialibrary)

[Manage assets](#nav_top_endpoints_medialibrary_manageassets)

[POST: Upload an asset to the media library](/docs/api/endpoints/media_library/manage_assets/create/)

[[Messages](/docs/api/endpoints/messaging/)](#nav_top_endpoints_messaging)

[Duplicate messages](#nav_top_endpoints_messaging_duplicatemessages)

[POST: Duplicate campaigns](/docs/api/endpoints/messaging/duplicate_messages/post_duplicate_campaigns/)

[POST: Duplicate Canvases](/docs/api/endpoints/messaging/duplicate_messages/post_duplicate_canvases/)

[Live activity](#nav_top_endpoints_messaging_liveactivity)

[POST: Start live activity](/docs/api/endpoints/messaging/live_activity/start/)

[POST: Update live activity](/docs/api/endpoints/messaging/live_activity/update/)

[Schedule messages](#nav_top_endpoints_messaging_schedulemessages)

[GET: List upcoming scheduled campaigns and Canvases](/docs/api/endpoints/messaging/schedule_messages/get_messages_scheduled/)

[POST: Delete scheduled messages](/docs/api/endpoints/messaging/schedule_messages/post_delete_scheduled_messages/)

[POST: Delete scheduled API-triggered Canvases](/docs/api/endpoints/messaging/schedule_messages/post_delete_scheduled_triggered_canvases/)

[POST: Delete scheduled API-triggered campaigns](/docs/api/endpoints/messaging/schedule_messages/post_delete_scheduled_triggered_messages/)

[POST: Create scheduled messages](/docs/api/endpoints/messaging/schedule_messages/post_schedule_messages/)

[POST: Schedule API-triggered campaigns](/docs/api/endpoints/messaging/schedule_messages/post_schedule_triggered_campaigns/)

[POST: Schedule API-triggered Canvases](/docs/api/endpoints/messaging/schedule_messages/post_schedule_triggered_canvases/)

[POST: Update scheduled messages](/docs/api/endpoints/messaging/schedule_messages/post_update_scheduled_messages/)

[POST: Update scheduled API-triggered campaigns](/docs/api/endpoints/messaging/schedule_messages/post_update_scheduled_triggered_campaigns/)

[POST: Update scheduled API-triggered Canvases](/docs/api/endpoints/messaging/schedule_messages/post_update_scheduled_triggered_canvases/)

[Send messages](#nav_top_endpoints_messaging_sendmessages)

[POST: Create send IDs](/docs/api/endpoints/messaging/send_messages/post_create_send_ids/)

[POST: Send messages immediately using the API only](/docs/api/endpoints/messaging/send_messages/post_send_messages/)

[POST: Send transactional emails using API-triggered delivery](/docs/api/endpoints/messaging/send_messages/post_send_transactional_message/)

[POST: Send campaigns using API-triggered delivery](/docs/api/endpoints/messaging/send_messages/post_send_triggered_campaigns/)

[POST: Send Canvas messages using API-triggered delivery](/docs/api/endpoints/messaging/send_messages/post_send_triggered_canvases/)

[[Preference center](/docs/api/endpoints/preference_center/)](#nav_top_endpoints_preferencecenter)

[GET: Generate preference center URL](/docs/api/endpoints/preference_center/get_create_url_preference_center/)

[GET: List preference centers](/docs/api/endpoints/preference_center/get_list_preference_center/)

[GET: View details for preference center](/docs/api/endpoints/preference_center/get_view_details_preference_center/)

[POST: Create preference center](/docs/api/endpoints/preference_center/post_create_preference_center/)

[PUT: Update preference center](/docs/api/endpoints/preference_center/put_update_preference_center/)

[[SCIM](/docs/api/endpoints/scim/)](#nav_top_endpoints_scim)

[DELETE: Remove dashboard user account](/docs/api/endpoints/scim/delete_existing_dashboard_user/)

[GET: Search existing dashboard user account by email](/docs/api/endpoints/scim/get_search_existing_dashboard_user/)

[GET: Look up an existing dashboard user account](/docs/api/endpoints/scim/get_see_user_account_information/)

[POST: Create new dashboard user account](/docs/api/endpoints/scim/post_create_user_account/)

[PUT: Update dashboard user account](/docs/api/endpoints/scim/put_update_existing_user_account/)

[[SDK authentication](/docs/api/endpoints/sdk_authentication/)](#nav_top_endpoints_sdkauthentication)

[POST: Create SDK authentication key](/docs/api/endpoints/sdk_authentication/post_create_sdk_authentication_key/)

[GET: List SDK authentication keys](/docs/api/endpoints/sdk_authentication/get_sdk_authentication_keys/)

[PUT: Set primary SDK authentication key](/docs/api/endpoints/sdk_authentication/put_primary_sdk_authentication_key/)

[DELETE: Remove SDK authentication key](/docs/api/endpoints/sdk_authentication/delete_sdk_authentication_key/)

[[SMS](/docs/api/endpoints/sms/)](#nav_top_endpoints_sms)

[GET: Query invalid phone numbers](/docs/api/endpoints/sms/get_query_invalid_numbers/)

[POST: Remove invalid phone numbers](/docs/api/endpoints/sms/post_remove_invalid_numbers/)

[[Subscription groups](/docs/api/endpoints/subscription_groups/)](#nav_top_endpoints_subscriptiongroups)

[GET: List users' subscription group status](/docs/api/endpoints/subscription_groups/get_list_user_subscription_group_status/)

[GET: List users subscription groups](/docs/api/endpoints/subscription_groups/get_list_user_subscription_groups/)

[POST: Update users subscription group status](/docs/api/endpoints/subscription_groups/post_update_user_subscription_group_status/)

[POST: Update users subscription group status v2](/docs/api/endpoints/subscription_groups/post_update_user_subscription_group_status_v2/)

[[Templates](/docs/api/endpoints/templates/)](#nav_top_endpoints_templates)

[Content blocks templates](#nav_top_endpoints_templates_contentblockstemplates)

[GET: List available content blocks](/docs/api/endpoints/templates/content_blocks_templates/get_list_email_content_blocks/)

[GET: See Content Blocks information](/docs/api/endpoints/templates/content_blocks_templates/get_see_email_content_blocks_information/)

[POST: Create content block](/docs/api/endpoints/templates/content_blocks_templates/post_create_email_content_block/)

[POST: Update content block](/docs/api/endpoints/templates/content_blocks_templates/post_update_content_block/)

[Email templates](#nav_top_endpoints_templates_emailtemplates)

[GET: List available email templates](/docs/api/endpoints/templates/email_templates/get_list_email_templates/)

[GET: See email template information](/docs/api/endpoints/templates/email_templates/get_see_email_template_information/)

[POST: Create email template](/docs/api/endpoints/templates/email_templates/post_create_email_template/)

[POST: Update email template](/docs/api/endpoints/templates/email_templates/post_update_email_template/)

[[Translations](/docs/api/endpoints/translations/)](#nav_top_endpoints_translations)

[Campaigns](#nav_top_endpoints_translations_campaigns)

[GET: View all translations for a campaign](/docs/api/endpoints/translations/campaigns/get_translation_campaign/)

[PUT: Update translation in a campaign](/docs/api/endpoints/translations/campaigns/put_update_translation_campaign/)

[GET: View default source values for campaign translation tags](/docs/api/endpoints/translations/campaigns/get_source_campaign/)

[Canvas](#nav_top_endpoints_translations_canvas)

[GET: View translation for a Canvas](/docs/api/endpoints/translations/canvas/get_translation_canvas/)

[PUT: Update translation in a Canvas](/docs/api/endpoints/translations/canvas/put_update_translation_canvas/)

[GET: View default source values for Canvas translation tags](/docs/api/endpoints/translations/canvas/get_source_canvas/)

[Email templates](#nav_top_endpoints_translations_emailtemplates)

[GET: View source translations for email template](/docs/api/endpoints/translations/email_templates/get_view_source_template/)

[GET: View specific translation and locale for email template](/docs/api/endpoints/translations/email_templates/get_view_translation_locale_template/)

[GET: View all translations and locales for email template](/docs/api/endpoints/translations/email_templates/get_view_translation_template/)

[PUT: Update translations for an email template](/docs/api/endpoints/translations/email_templates/put_update_template/)

[[User data](/docs/api/endpoints/user_data/)](#nav_top_endpoints_userdata)

[POST: Create new user alias](/docs/api/endpoints/user_data/post_user_alias/)

[POST: Update user alias](/docs/api/endpoints/user_data/post_users_alias_update/)

[POST: Identify users](/docs/api/endpoints/user_data/post_user_identify/)

[POST: Create and update users](/docs/api/endpoints/user_data/post_user_track/)

[POST: Create and update users (synchronous)](/docs/api/endpoints/user_data/post_user_track_synchronous/)

[POST: Delete users](/docs/api/endpoints/user_data/post_user_delete/)

[POST: Merge users](/docs/api/endpoints/user_data/post_users_merge/)

[[External ID migration](/docs/api/endpoints/user_data/external_id_migration/)](#nav_top_endpoints_userdata_externalidmigration)

[POST: Rename external ID](/docs/api/endpoints/user_data/external_id_migration/post_external_ids_rename/)

[POST: Remove external ID](/docs/api/endpoints/user_data/external_id_migration/post_external_ids_remove/)

[[Objects & filters](/docs/api/objects_filters/)](#nav_top_objectsfilters)

[Canvas context object](/docs/api/objects_filters/context_object/)

[Connected audience filter & object](/docs/api/objects_filters/connected_audience/)

[Event object](/docs/api/objects_filters/event_object/)

[Purchase object](/docs/api/objects_filters/purchase_object/)

[Recipients object](/docs/api/objects_filters/recipient_object/)

[Aliases to identify object](/docs/api/objects_filters/aliases_to_identify/)

[Trigger properties object](/docs/api/objects_filters/trigger_properties_object/)

[User alias object](/docs/api/objects_filters/user_alias_object/)

[User attributes object](/docs/api/objects_filters/user_attributes_object/)

[Schedule object](/docs/api/objects_filters/schedule_object/)

[Message objects](#nav_top_objectsfilters_messaging)

[Android objects](/docs/api/objects_filters/messaging/android_object/)

[Apple object](/docs/api/objects_filters/messaging/apple_object/)

[Content Card object](/docs/api/objects_filters/messaging/content_cards_object/)

[Email object](/docs/api/objects_filters/messaging/email_object/)

[Kindle and FireOS push object](/docs/api/objects_filters/messaging/kindle_and_fireos_object/)

[SMS object](/docs/api/objects_filters/messaging/sms_object/)

[Web object](/docs/api/objects_filters/messaging/web_objects/)

[Webhook object](/docs/api/objects_filters/messaging/webhook_object/)

[WhatsApp object](/docs/api/objects_filters/messaging/whats_app_object/)

[API overview](/docs/api/basics/)

[API identifier types](/docs/api/identifier_types/)

[Errors & responses](/docs/api/errors/)

[Data retention](/docs/api/data_retention/)

[Postman and sample requests](/docs/api/postman_collection/)

[API network connectivity issues](/docs/api/network_connectivity_issues/)

[Rate limits](/docs/api/api_limits/)

[API use cases](/docs/api/use_cases/)

[[API campaigns](/docs/api/api_campaigns/)](#nav_top_apicampaigns)

[Transactional campaigns](/docs/api/api_campaigns/transactional_api_campaign/)

[BRAZE SYSTEM STATUS

Checking Braze Status](https://braze.statuspage.io)

# Export campaign details

get

/campaigns/details

> Use this endpoint to retrieve relevant information on a specified campaign, which can be identified by the `campaign_id`.

If you want to retrieve Canvas data, refer to the [Export Canvas details](/docs/api/endpoints/export/canvas/get_canvas_details/) endpoint.

[See me in Postman](https://documenter.getpostman.com/view/4689407/SVYrsdsG?version=latest#aad2a811-7237-43b1-9d64-32042eabecd9)

## Prerequisites

To use this endpoint, you’ll need an [API key](/docs/api/basics#rest-api-key/) with the `campaigns.details` permission.

## Rate limit

We apply the default Braze rate limit of 250,000 requests per hour to this endpoint, as documented in [API rate limits](/docs/api/api_limits/).

## Request parameters

| Parameter | Required | Data Type | Description |
| --- | --- | --- | --- |
| `campaign_id` | Required | String | See [campaign API identifier](/docs/api/identifier_types/).   The `campaign_id` for API campaigns can be found on the [API Keys](/docs/user_guide/administrative/app_settings/api_settings_tab/) page and the **Campaign Details** page within your dashboard; or you can use the [Export campaigns list endpoint](#campaign-list-endpoint). |
| `post_launch_draft_version` | Optional | Boolean | For messages that have a post-launch draft, setting this to `true` will show any draft changes available. Defaults to `false` |

## Example request

```
|  |  |
| --- | --- |
| ``` 1 2 ``` | ``` curl --location -g --request GET 'https://rest.iad-01.braze.com/campaigns/details?campaign_id={{campaign_identifier}}' \ --header 'Authorization: Bearer YOUR-REST-API-KEY' ``` |
```

## Responses

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 ``` | ``` {     "message": (required, string) the status of the export, returns 'success' when completed without errors,     "created_at" : (string) the date created as ISO 8601 date,     "updated_at" : (string) the date last updated as ISO 8601 date,     "archived": (boolean) whether this campaign is archived,     "draft": (boolean) whether this campaign is a draft,     "enabled": (boolean) whether this campaign is active or not,     "has_post_launch_draft": (boolean) whether this campaign has a post-launch draft,     "name" : (string) the campaign name,     "description" : (string) the campaign description,     "schedule_type" : (string) the type of scheduling action,     "channels" : (array) the list of channels to send via,     "first_sent" : (string) the date and hour of first sent as ISO 8601 date,     "last_sent" : (string) the date and hour of last sent as ISO 8601 date,     "tags" : (array) the tag names associated with the campaign,     "teams" : (array) the names of the Teams associated with the campaign,     "messages": {         "message_variation_id": (string) { // <=This is the actual id             "channel": (string) the channel type of the message, must be either email, ios_push, webhook, content_card, in-app_message, or sms,             "name": (string) the name of the message in the dashboard (eg., "Variation 1")             ... channel-specific fields for this message, see the following messages section ...         }     },     "conversion_behaviors": (array) the conversion event behaviors assigned to the campaign, see the following conversions behavior section. } ``` |
```

### Messages by channel

The `messages` response will contain information about each message. The following includes example message responses for each channel:

#### Push

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 7 8 9 10 ``` | ``` {     "channel": (string) the description of the channel, such as "ios_push" or "android_push",     "name": (string) the name of the variant,     "alert": (string) the alert body text,     "extras": (hash) any key-value pairs provided,     "title": (string) the alert title text,     "action": (string) action link from click,     "image_url": (string) the image URL for an Android notification image, an iOS notification image, or a Web push icon image,     "large_image_url": (string) the web notification image URL for Android Chrome and Windows web push actions; null in other cases } ``` |
```

#### Email

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 ``` | ``` {     "channel": "email",     "name": (string) the name of the variant,     "extras": (array) the email extras,     "subject": (string) the subject,     "body": (string) the HTML body,     "from": (string) the from address and display name,     "reply_to": (string) the reply-to for message, if different than "from" address,     "title": (string) the name of the email,     "amp_body": (string) the AMP HTML body,     "preheader": (string) the preheader,     "custom_plain_text": (string) the custom plain text,     "should_inline_css": (boolean) whether there should be inline CSS,     "should_whitespace_header": (boolean) whether there should be a whitespace header,     "email_headers": (array) list of email headers } ``` |
```

#### In-app messages

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 ``` | ``` {     "type": (string) the description of in-app message type, such as "survey",     "data": {         "pages": [             {                 "header":                     {                          "text":(string) the display text for the header of the survey                     }                 "choices": [                     {                        "choice_id": (string) the choice identifier,                        "text": (string) the display text,                        "custom_attribute_key": (string) the custom attribute key,                        "custom_attribute_value": (sting) the custom attribute value,                        "deleted": (boolean) deleted from live campaign                     },                     ...                 ]             }         ]     } } ``` |
```

#### Content Cards

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 ``` | ``` {     "channel": "content_cards",     "name": (string) the name of variant,     "extras": (hash) any key-value pairs provided; only present if at least one key-value pair has been set } ``` |
```

#### Webhook

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 7 8 ``` | ``` {     "channel": "webhook",     "url": (string) the URL for webhook,     "body": (string) the payload body,     "type": (string) the body content type,     "headers": (hash) the specified request headers,     "method": (string) the HTTP method, either POST or GET } ``` |
```

#### SMS

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 ``` | ``` {   "channel": "sms",   "body": (string) the payload body,   "from": (string) the list of numbers associated with the subscription group,   "subscription_group_id": (string) the API id of the subscription group targeted in the SMS message } ``` |
```

#### WhatsApp

##### Template messages

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 7 8 9 10 ``` | ``` {   "channel": "whats_app",   "subscription_group_id": (string) the API ID of the subscription group selected in the WhatsApp message   "from": (array) the list of strings of the numbers associated with the subscription group,   "template_name": (string) the name of the WhatsApp template being sent,   "template_language_code": (string) the language code of the WhatsApp template being sent,   "header_variables": (array) the list of strings, if present, of Liquid variables being inserted into header of WhatsApp template being sent,   "body_variables": (array) the list of strings, if present, of Liquid variables being inserted into body of WhatsApp template being sent,   "button_variables": (array) the list of strings, if present, of Liquid variables being inserted into buttons of WhatsApp template being sent } ``` |
```

##### Response messages

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 7 8 9 10 ``` | ``` {   "channel": "whats_app",   "subscription_group_id": (string) the API ID of the subscription group selected in the WhatsApp message,   "from": (array) list of strings of the numbers associated with the subscription group,   "layout": (string) the name of the WhatsApp template being sent (text or media or quick-reply),   "header_text": (string, optional) the text, if present, of the header of the message being sent,   "body_text": (string, optional) the text, if present, of the body of the message being sent,   "footer_text": (string, optional) the text, if present, of the footer of the message being sent,   "buttons": (array) list of button objects in the message being sent ({"text": (string) the text of the button}) } ``` |
```

#### Control messages

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 ``` | ``` {     "channel": (string) the description of the channel that the control is for,     "type": "control" } ``` |
```

### Conversion behaviors

The `conversion_behaviors` array contains information about each conversion event behavior set for the campaign. These behaviors are in order as set by the campaign. For example, Conversion Event A is the first item in the array, Conversion Event B is the second, and so on. The following lists example conversion event behavior responses:

#### Clicks email

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 ``` | ``` {     "type": "Clicks Email",     "window": (integer) the number of seconds during which the user can convert on this event, such as 86400, which is 24 hours } ``` |
```

#### Opens email

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 ``` | ``` {     "type": "Opens Email",     "window": (integer) the number of seconds during which the user can convert on this event, such as 86400, which is 24 hours } ``` |
```

#### Makes purchase (any purchase)

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 ``` | ``` {     "type": "Makes Any Purchase",     "window": (integer) the number of seconds during which the user can convert on this event, such as 86400, which is 24 hours } ``` |
```

#### Makes purchase (specific product)

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 ``` | ``` {     "type": "Makes Specific Purchase",     "window": (integer) the number of seconds during which the user can convert on this event, such as 86400, which is 24 hours,     "product": (string) the name of the product, such as "Feline Body Armor" } ``` |
```

#### Performs custom event

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 ``` | ``` {     "type": "Performs Custom Event",     "window": (integer) the number of seconds during which the user can convert on this event, such as 86400, which is 24 hours,     "custom_event_name": (string) the name of the event, such as "Used Feline Body Armor" } ``` |
```

#### Upgrades app

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 ``` | ``` {     "type": "Upgrades App",     "window": (integer) the number of seconds during which the user can convert on this event, such as 86400, which is 24 hours,     "app_ids": (array or null) array of app ids, such as ["12345", "67890"], or `null` if "Track sessions for any app" is selected in the UI } ``` |
```

#### Uses app

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 ``` | ``` {     "type": "Starts Session",     "window": (integer) the number of seconds during which the user can convert on this event, such as 86400, which is 24 hours,     "app_ids": (array or null) array of app ids, such as ["12345", "67890"], or `null` if "Track sessions for any app" is selected in the UI } ``` |
```

**tip:**

For help with CSV and API exports, visit [Export troubleshooting](/docs/user_guide/data/export_braze_data/export_troubleshooting/).

* © Braze. All Rights Reserved
* [Privacy Policy](https://www.braze.com/privacy/)
* Cookies

[![Github](/docs/assets/img/GitHub-Mark-32px.png)](https://github.com/braze-inc/braze-docs/blob/develop/_docs/_api/endpoints/export/campaigns/get_campaign_details.md)

New Stuff!