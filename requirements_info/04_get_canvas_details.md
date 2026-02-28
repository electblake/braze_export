# Braze Documentation Snapshot

- Source: https://www.braze.com/docs/api/endpoints/export/canvas/get_canvas_details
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

[GET: Export campaign details](/docs/api/endpoints/export/campaigns/get_campaign_details/)

[GET: Export campaigns list](/docs/api/endpoints/export/campaigns/get_campaigns/)

[GET: Export send analytics](/docs/api/endpoints/export/campaigns/get_send_analytics/)

[Canvas](#nav_top_endpoints_export_canvas)

[GET: Export Canvas data series analytics](/docs/api/endpoints/export/canvas/get_canvas_analytics/)

[GET: Export Canvas data summary analytics](/docs/api/endpoints/export/canvas/get_canvas_analytics_summary/)

GET: Export Canvas details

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

# Export Canvas details

get

/canvas/details

> Use this endpoint to export metadata about a Canvas, such as the name, time created, current status, and more.

[See me in Postman](https://documenter.getpostman.com/view/4689407/SVYrsdsG?version=latest#5188873c-13a3-4aaf-a54b-9fa1daeac5f8)

## Prerequisites

To use this endpoint, you’ll need an [API key](/docs/api/basics#rest-api-key/) with the `canvas.details` permission.

## Rate limit

We apply the default Braze rate limit of 250,000 requests per hour to this endpoint, as documented in [API rate limits](/docs/api/api_limits/).

## Request parameters

| Parameter | Required | Data Type | Description |
| --- | --- | --- | --- |
| `canvas_id` | Required | String | See [Canvas API Identifier](/docs/api/identifier_types/) |
| `post_launch_draft_version` | Optional | Boolean | For Canvases that have a post-launch draft, setting this to `true` will show any draft changes available. Defaults to `false` |

## Example request

```
|  |  |
| --- | --- |
| ``` 1 2 ``` | ``` curl --location -g --request GET 'https://rest.iad-01.braze.com/canvas/details?canvas_id={{canvas_identifier}}' \ --header 'Authorization: Bearer YOUR-REST-API-KEY' ``` |
```

## Responses

**note:**

All Canvas steps have a `next_paths` field, which is an array of `{name, next_step_id}` data. For Message steps, the `next_step_ids` field will be present, but will not contain data for other Canvas steps.

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 ``` | ``` {   "created_at": (string) the date created as ISO 8601 date,   "updated_at": (string) the date updated as ISO 8601 date,   "name": (string) the Canvas name,   "description": (string) the Canvas description,   "archived": (boolean) whether this Canvas is archived,   "draft": (boolean) whether this Canvas is a draft,   "enabled": (boolean) whether this Canvas is active or not,   "has_post_launch_draft": (boolean) whether this Canvas has a post-launch draft,   "schedule_type": (string) the type of scheduling action,   "first_entry": (string) the date of first entry as ISO 8601 date,   "last_entry": (string) the date of last entry as ISO 8601 date,   "channels": (array of strings) step channels used with Canvas,   "variants": [     {       "name": (string) the name of variant,       "id": (string) the API identifier of the variant,       "first_step_ids": (array of strings) the API identifiers for first steps in variant,       "first_step_id": (string) the API identifier of first step in variant (deprecated in November 2017, only included if the variant has only one first step)     },     ... (more variations)   ],   "tags": (array of strings) the tag names associated with the Canvas,   "teams" : (array) the names of the Teams associated with the Canvas,   "steps": [     {       "name": (string) the name of step,       "type" (string) the type of Canvas component,       "id": (string) the API identifier of the step,       "next_step_ids": (array of strings) IDs for next steps that are full steps or Message steps,       "next_paths": { (array of objects)       // for Decision Splits, this property should evaluate to "Yes" or "No"       // for Audience Path and Action Paths, this property should evaluate to the group name       // for Experiment Paths, this property should evaluate to the path name       // for other steps, this property should evaluate to "null"         "name": (string) name the name of step,         "next_step_id": (string) IDs for next steps that are full steps or Message steps,         }       "channels": (array of strings) the channels used in step,       "messages": {           "message_variation_id": (string) {  // <=This is the actual id               "channel": (string) the channel type of the message (for example, "email"),               // channel-specific fields for this message, see Campaign Details endpoint API Response for example message responses           }       }     },     ... (more steps)   ],   "message": (required, string) the status of the export, returns 'success' when completed without errors } ``` |
```

### Messages by channel

The following is an example response that includes Canvas messages sent through different channels (email, push, SMS, and in-app messages):

```
|  |  |
| --- | --- |
| ``` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 ``` | ``` {   "message": "success",   "created_at": "2023-01-01T12:00:00Z",   "updated_at": "2023-01-10T12:00:00Z",   "name": "Multi-Channel Engagement",   "description": "Complete profile reminder via multiple channels",   "archived": false,   "draft": false,   "enabled": true,   "has_post_launch_draft": true,   "schedule_type": "date",   "first_entry": "2023-01-01T12:00:00Z",   "last_entry": "2023-01-10T12:00:00Z",   "channels": ["email", "push", "sms", "in_app_message"],   "variants": [     {       "name": "Variant 1",       "id": "variant_1_id",       "first_step_ids": ["step_1"]     }   ],   "tags": ["engagement", "multi-channel"],   "teams": ["Marketing Team"],   "steps": [     {       "name": "Welcome Email",       "type": "email",       "id": "step_1",       "next_step_ids": ["step_2"],       "next_paths": [         {           "name": "Next Step",           "next_step_id": "step_2"         }       ],       "channels": ["email"],       "messages": {         "message_1": {           "channel": "email",           "subject": "Welcome to Kitchenerie!",           "body": "<html><body>Welcome to the Kitchenerie family, !</body></html>",           "created_at": "2023-01-01T12:00:00Z",           "updated_at": "2023-01-01T12:00:00Z"         }       }     },     {       "name": "Follow-Up Push Notification",       "type": "push",       "id": "step_2",       "next_step_ids": ["step_3"],       "next_paths": [         {           "name": "Next Step",           "next_step_id": "step_3"         }       ],       "channels": ["push"],       "messages": {         "message_2": {           "channel": "push",           "title": "Don't Forget to Complete Your Kitchenerie Profile",           "body": "Complete your Kitchenerie profile for access to special offers and local events.",           "created_at": "2023-01-02T12:00:00Z",           "updated_at": "2023-01-02T12:00:00Z"         }       }     },     {       "name": "Reminder SMS",       "type": "sms",       "id": "step_3",       "next_step_ids": ["step_4"],       "next_paths": [         {           "name": "Next Step",           "next_step_id": "step_4"         }       ],       "channels": ["sms"],       "messages": {         "message_3": {           "channel": "sms",           "body": "Hi , remember to complete Kitchenerie your profile!",           "created_at": "2023-01-03T12:00:00Z",           "updated_at": "2023-01-03T12:00:00Z"         }       }     },     {       "name": "In-App Message",       "type": "in_app_message",       "id": "step_4",       "next_step_ids": [],       "next_paths": [],       "channels": ["in_app_message"],       "messages": {         "message_4": {           "channel": "in_app_message",           "header": "Complete Your Kitchenerie Profile",           "body": "Complete your Kitchenerie profile to unlock access to savings and local events!",           "created_at": "2023-01-04T12:00:00Z",           "updated_at": "2023-01-04T12:00:00Z"         }       }     }   ] } ``` |
```

**tip:**

For help with CSV and API exports, visit [Export troubleshooting](/docs/user_guide/data/export_braze_data/export_troubleshooting/).

* © Braze. All Rights Reserved
* [Privacy Policy](https://www.braze.com/privacy/)
* Cookies

[![Github](/docs/assets/img/GitHub-Mark-32px.png)](https://github.com/braze-inc/braze-docs/blob/develop/_docs/_api/endpoints/export/canvas/get_canvas_details.md)

New Stuff!