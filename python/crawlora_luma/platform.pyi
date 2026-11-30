from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelLumaUserEventsResponse = TypedDict('ModelLumaUserEventsResponse', {
    'entries': NotRequired[list[ModelLumaEventEntry]],
    'has_more': NotRequired[bool],
    'next_cursor': NotRequired[str],
    'period': NotRequired[Literal['future', 'past']],
    'user_api_id': NotRequired[str],
}, total=False)

ModelLumaEventEntry = TypedDict('ModelLumaEventEntry', {
    'api_id': NotRequired[str],
    'calendar': NotRequired[ModelLumaPublicCalendar],
    'cover_image': NotRequired[dict[str, Any]],
    'event': NotRequired[ModelLumaPublicEvent],
    'extras': NotRequired[dict[str, Any]],
    'featured_city': NotRequired[ModelLumaFeaturedCity],
    'featured_guests': NotRequired[list[ModelLumaPublicHost]],
    'guest_count': NotRequired[int],
    'hosts': NotRequired[list[ModelLumaPublicHost]],
    'platform': NotRequired[str],
    'registration_availability': NotRequired[str],
    'start_at': NotRequired[str],
    'status': NotRequired[str],
    'submitted_by_user_api_id': NotRequired[str],
    'tags': NotRequired[list[ModelLumaCalendarTag]],
    'ticket_count': NotRequired[int],
    'ticket_info': NotRequired[ModelLumaTicketInfo],
    'waitlist_active': NotRequired[bool],
}, total=False)

ModelLumaTicketInfo = TypedDict('ModelLumaTicketInfo', {
    'is_free': NotRequired[bool],
    'is_near_capacity': NotRequired[bool],
    'is_sold_out': NotRequired[bool],
    'max_price': NotRequired[ModelLumaTicketPrice],
    'price': NotRequired[ModelLumaTicketPrice],
    'require_approval': NotRequired[bool],
    'spots_remaining': NotRequired[int],
}, total=False)

ModelLumaTicketPrice = TypedDict('ModelLumaTicketPrice', {
    'cents': NotRequired[int],
    'currency': NotRequired[str],
    'is_flexible': NotRequired[bool],
    'min_cents': NotRequired[int],
}, total=False)

ModelLumaCalendarTag = TypedDict('ModelLumaCalendarTag', {
    'api_id': NotRequired[str],
    'color': NotRequired[str],
    'name': NotRequired[str],
    'upcoming_event_count': NotRequired[int],
}, total=False)

ModelLumaPublicHost = TypedDict('ModelLumaPublicHost', {
    'api_id': NotRequired[str],
    'avatar_url': NotRequired[str],
    'bio_short': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'first_name': NotRequired[str],
    'instagram_handle': NotRequired[str],
    'is_verified': NotRequired[bool],
    'last_name': NotRequired[str],
    'linkedin_handle': NotRequired[str],
    'name': NotRequired[str],
    'tiktok_handle': NotRequired[str],
    'timezone': NotRequired[str],
    'twitter_handle': NotRequired[str],
    'username': NotRequired[str],
    'website': NotRequired[str],
    'youtube_handle': NotRequired[str],
}, total=False)

ModelLumaFeaturedCity = TypedDict('ModelLumaFeaturedCity', {
    'api_id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelLumaPublicEvent = TypedDict('ModelLumaPublicEvent', {
    'api_id': NotRequired[str],
    'calendar_api_id': NotRequired[str],
    'coordinate': NotRequired[ModelLumaCoordinate],
    'cover_url': NotRequired[str],
    'end_at': NotRequired[str],
    'event_type': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'geo_address_info': NotRequired[ModelLumaPublicLocation],
    'geo_address_visibility': NotRequired[str],
    'hide_rsvp': NotRequired[bool],
    'location_type': NotRequired[str],
    'name': NotRequired[str],
    'one_to_one': NotRequired[bool],
    'recurrence_id': NotRequired[str],
    'show_guest_list': NotRequired[bool],
    'social_image_url': NotRequired[str],
    'start_at': NotRequired[str],
    'timezone': NotRequired[str],
    'url': NotRequired[str],
    'user_api_id': NotRequired[str],
    'visibility': NotRequired[str],
    'waitlist_enabled': NotRequired[bool],
    'waitlist_status': NotRequired[str],
}, total=False)

ModelLumaPublicLocation = TypedDict('ModelLumaPublicLocation', {
    'address': NotRequired[str],
    'apple_maps_place_id': NotRequired[str],
    'city': NotRequired[str],
    'city_state': NotRequired[str],
    'country': NotRequired[str],
    'country_code': NotRequired[str],
    'description': NotRequired[str],
    'full_address': NotRequired[str],
    'localized': NotRequired[dict[str, Any]],
    'mode': NotRequired[str],
    'place_coordinate': NotRequired[ModelLumaCoordinate],
    'place_id': NotRequired[str],
    'region': NotRequired[str],
    'region_short': NotRequired[str],
    'short_address': NotRequired[str],
    'sublocality': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelLumaCoordinate = TypedDict('ModelLumaCoordinate', {
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

ModelLumaPublicCalendar = TypedDict('ModelLumaPublicCalendar', {
    'access_level': NotRequired[str],
    'api_id': NotRequired[str],
    'avatar_url': NotRequired[str],
    'cover_image_url': NotRequired[str],
    'description_short': NotRequired[str],
    'end_date': NotRequired[str],
    'event_submission_restriction': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'instagram_handle': NotRequired[str],
    'is_blocked': NotRequired[bool],
    'is_personal': NotRequired[bool],
    'is_verified': NotRequired[bool],
    'latitude': NotRequired[float],
    'launch_status': NotRequired[str],
    'linkedin_handle': NotRequired[str],
    'location': NotRequired[ModelLumaCalendarLocation],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'refund_policy': NotRequired[str],
    'slug': NotRequired[str],
    'social_image_url': NotRequired[str],
    'start_date': NotRequired[str],
    'tiktok_handle': NotRequired[str],
    'timezone': NotRequired[str],
    'tint_color': NotRequired[str],
    'twitter_handle': NotRequired[str],
    'website': NotRequired[str],
    'youtube_handle': NotRequired[str],
}, total=False)

ModelLumaCalendarLocation = TypedDict('ModelLumaCalendarLocation', {
    'city': NotRequired[str],
    'country': NotRequired[str],
    'country_code': NotRequired[str],
    'place_id': NotRequired[str],
    'region': NotRequired[str],
    'timezone': NotRequired[str],
}, total=False)

ModelLumaUserResponse = TypedDict('ModelLumaUserResponse', {
    'block_robots': NotRequired[bool],
    'event_attended_count': NotRequired[int],
    'event_hosted_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'joined_at': NotRequired[str],
    'profile_url': NotRequired[str],
    'user': NotRequired[ModelLumaPublicHost],
}, total=False)

ModelLumaPlacesResponse = TypedDict('ModelLumaPlacesResponse', {
    'ordered_by': NotRequired[str],
    'places': NotRequired[list[ModelLumaPlaceEntry]],
    'total': NotRequired[int],
}, total=False)

ModelLumaPlaceEntry = TypedDict('ModelLumaPlaceEntry', {
    'distance_km': NotRequired[float],
    'event_count': NotRequired[int],
    'num_events': NotRequired[int],
    'place': NotRequired[ModelLumaPlace],
}, total=False)

ModelLumaPlace = TypedDict('ModelLumaPlace', {
    'api_id': NotRequired[str],
    'description': NotRequired[str],
    'event_count': NotRequired[int],
    'featured_event_api_ids': NotRequired[list[str]],
    'geo_continent': NotRequired[str],
    'geo_continent_name': NotRequired[str],
    'hero_image_desktop_url': NotRequired[str],
    'hero_image_mobile_url': NotRequired[str],
    'hero_image_square_url': NotRequired[str],
    'icon_url': NotRequired[str],
    'is_launched': NotRequired[bool],
    'latitude': NotRequired[float],
    'locales': NotRequired[list[str]],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'publication_name': NotRequired[str],
    'slug': NotRequired[str],
    'social_image_url': NotRequired[str],
    'timezone': NotRequired[str],
    'tint_color': NotRequired[str],
}, total=False)

ModelLumaPlaceEventsResponse = TypedDict('ModelLumaPlaceEventsResponse', {
    'entries': NotRequired[list[ModelLumaEventEntry]],
    'has_more': NotRequired[bool],
    'next_cursor': NotRequired[str],
}, total=False)

ModelLumaPlaceCalendarsResponse = TypedDict('ModelLumaPlaceCalendarsResponse', {
    'calendars': NotRequired[list[ModelLumaPublicCalendar]],
}, total=False)

ModelLumaPlaceResponse = TypedDict('ModelLumaPlaceResponse', {
    'place': NotRequired[ModelLumaPlace],
}, total=False)

ModelLumaEventDetailResponse = TypedDict('ModelLumaEventDetailResponse', {
    'accepts_usdc_for_usd': NotRequired[bool],
    'api_id': NotRequired[str],
    'calendar': NotRequired[ModelLumaPublicCalendar],
    'can_register_for_multiple_tickets': NotRequired[bool],
    'categories': NotRequired[list[ModelLumaCategory]],
    'collaborating_calendars': NotRequired[list[ModelLumaPublicCalendar]],
    'contact_host_via_chat': NotRequired[bool],
    'cover_image': NotRequired[dict[str, Any]],
    'cover_video': NotRequired[dict[str, Any]],
    'description': NotRequired[str],
    'eth_address_requirement': NotRequired[str],
    'event': NotRequired[ModelLumaPublicEvent],
    'extras': NotRequired[dict[str, Any]],
    'faqs': NotRequired[dict[str, Any]],
    'featured_city': NotRequired[ModelLumaFeaturedCity],
    'featured_guests': NotRequired[list[ModelLumaPublicHost]],
    'featured_infos': NotRequired[dict[str, Any]],
    'font_title': NotRequired[str],
    'guest_count': NotRequired[int],
    'has_available_ticket_types': NotRequired[bool],
    'has_multiple_ticket_types': NotRequired[bool],
    'hosts': NotRequired[list[ModelLumaPublicHost]],
    'locale': NotRequired[str],
    'name': NotRequired[str],
    'name_requirement': NotRequired[str],
    'payment_methods': NotRequired[dict[str, Any]],
    'phone_number_requirement': NotRequired[str],
    'refund_policy': NotRequired[str],
    'registration_availability': NotRequired[str],
    'registration_questions': NotRequired[dict[str, Any]],
    'sessions': NotRequired[dict[str, Any]],
    'show_unlock_code_option': NotRequired[bool],
    'social_image': NotRequired[dict[str, Any]],
    'social_video': NotRequired[dict[str, Any]],
    'solana_address_requirement': NotRequired[str],
    'sold_out': NotRequired[bool],
    'theme_meta': NotRequired[dict[str, Any]],
    'ticket_count': NotRequired[int],
    'ticket_info': NotRequired[ModelLumaTicketInfo],
    'ticket_times': NotRequired[dict[str, Any]],
    'ticket_transfer_enabled': NotRequired[bool],
    'ticket_types': NotRequired[list[ModelLumaTicketType]],
    'tint_color': NotRequired[str],
    'waitlist_active': NotRequired[bool],
}, total=False)

ModelLumaTicketType = TypedDict('ModelLumaTicketType', {
    'api_id': NotRequired[str],
    'cents': NotRequired[int],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'end_at': NotRequired[str],
    'ethereum_token_requirements': NotRequired[dict[str, Any]],
    'event_api_id': NotRequired[str],
    'is_disabled': NotRequired[bool],
    'is_flexible': NotRequired[bool],
    'is_hidden': NotRequired[bool],
    'max_capacity': NotRequired[int],
    'max_per_guest': NotRequired[int],
    'membership_restriction': NotRequired[dict[str, Any]],
    'min_cents': NotRequired[int],
    'name': NotRequired[str],
    'num_guests': NotRequired[int],
    'num_tickets_registered': NotRequired[int],
    'position': NotRequired[str],
    'require_approval': NotRequired[bool],
    'spots_remaining': NotRequired[int],
    'start_at': NotRequired[str],
    'time_window_name_format': NotRequired[str],
    'timezone': NotRequired[str],
    'tint_color': NotRequired[str],
    'type': NotRequired[str],
    'valid_end_at': NotRequired[str],
    'valid_start_at': NotRequired[str],
}, total=False)

ModelLumaCategory = TypedDict('ModelLumaCategory', {
    'api_id': NotRequired[str],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'event_count': NotRequired[int],
    'hero_image_desktop_url': NotRequired[str],
    'icon_url': NotRequired[str],
    'name': NotRequired[str],
    'num_upcoming_events': NotRequired[int],
    'page_title': NotRequired[str],
    'simple_icon_url': NotRequired[str],
    'slug': NotRequired[str],
    'social_image_url': NotRequired[str],
    'subscriber_count': NotRequired[int],
    'tint_color': NotRequired[str],
}, total=False)

ModelLumaDiscoverResponse = TypedDict('ModelLumaDiscoverResponse', {
    'calendars': NotRequired[list[ModelLumaDiscoverCalendar]],
    'categories': NotRequired[list[ModelLumaDiscoverCategory]],
    'featured_place': NotRequired[ModelLumaDiscoverFeaturedPlace],
    'places': NotRequired[list[ModelLumaPlaceEntry]],
}, total=False)

ModelLumaDiscoverFeaturedPlace = TypedDict('ModelLumaDiscoverFeaturedPlace', {
    'calendars': NotRequired[list[ModelLumaDiscoverCalendar]],
    'distance_km': NotRequired[float],
    'event_count': NotRequired[int],
    'events': NotRequired[list[ModelLumaEventEntry]],
    'num_events': NotRequired[int],
    'place': NotRequired[ModelLumaPlace],
}, total=False)

ModelLumaDiscoverCalendar = TypedDict('ModelLumaDiscoverCalendar', {
    'api_id': NotRequired[str],
    'calendar': NotRequired[ModelLumaPublicCalendar],
    'end_date': NotRequired[str],
    'event_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'follower_count': NotRequired[int],
    'start_date': NotRequired[str],
    'subscriber_count': NotRequired[int],
    'upcoming_event_count': NotRequired[int],
}, total=False)

ModelLumaDiscoverCategory = TypedDict('ModelLumaDiscoverCategory', {
    'api_id': NotRequired[str],
    'category': NotRequired[ModelLumaCategory],
    'created_at': NotRequired[str],
    'event_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'num_upcoming_events': NotRequired[int],
    'subscriber_count': NotRequired[int],
}, total=False)

ModelLumaCategoryDetailResponse = TypedDict('ModelLumaCategoryDetailResponse', {
    'category': NotRequired[ModelLumaCategory],
    'featured_calendars': NotRequired[list[ModelLumaDiscoverCalendar]],
    'num_upcoming_events': NotRequired[int],
    'subscriber_count': NotRequired[int],
    'timeline_calendars': NotRequired[list[ModelLumaDiscoverCalendar]],
}, total=False)

ModelLumaCategoriesResponse = TypedDict('ModelLumaCategoriesResponse', {
    'entries': NotRequired[list[ModelLumaCategoryEntry]],
    'has_more': NotRequired[bool],
    'next_cursor': NotRequired[str],
}, total=False)

ModelLumaCategoryEntry = TypedDict('ModelLumaCategoryEntry', {
    'api_id': NotRequired[str],
    'category': NotRequired[ModelLumaCategory],
    'created_at': NotRequired[str],
    'event_count': NotRequired[int],
    'num_upcoming_events': NotRequired[int],
    'subscriber_count': NotRequired[int],
}, total=False)

ModelLumaCalendarDetailResponse = TypedDict('ModelLumaCalendarDetailResponse', {
    'avatar_palette': NotRequired[dict[str, Any]],
    'calendar': NotRequired[ModelLumaPublicCalendar],
    'categories': NotRequired[dict[str, Any]],
    'cover_image': NotRequired[dict[str, Any]],
    'event_start_ats': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'featured_items': NotRequired[list[ModelLumaEventEntry]],
    'follower_count': NotRequired[int],
    'has_upcoming_events': NotRequired[bool],
    'tags': NotRequired[list[ModelLumaCalendarTag]],
    'upcoming': NotRequired[ModelLumaPlaceEventsResponse],
    'upcoming_event_count': NotRequired[int],
}, total=False)

LumaCalendarResponse = ModelLumaCalendarDetailResponse
LumaCalendarParams = TypedDict('LumaCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

LumaCalendarEventsResponse = ModelLumaPlaceEventsResponse
LumaCalendarEventsParams = TypedDict('LumaCalendarEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'calendar_api_id': Required[str],
    'period': NotRequired[Literal['future', 'past', 'specific']],
    'after': NotRequired[str],
    'before': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaCategoriesResponse = ModelLumaCategoriesResponse
LumaCategoriesParams = TypedDict('LumaCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LumaCategoryResponse = ModelLumaCategoryDetailResponse
LumaCategoryParams = TypedDict('LumaCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[Literal['family', 'books', 'games', 'tech', 'food', 'ai', 'running', 'arts', 'climate', 'fitness', 'wellness', 'crypto']],
}, total=False)

LumaCategoryEventsResponse = ModelLumaPlaceEventsResponse
LumaCategoryEventsParams = TypedDict('LumaCategoryEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[Literal['family', 'books', 'games', 'tech', 'food', 'ai', 'running', 'arts', 'climate', 'fitness', 'wellness', 'crypto']],
    'query': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

LumaDiscoverResponse = ModelLumaDiscoverResponse
LumaDiscoverParams = TypedDict('LumaDiscoverParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'latitude': Required[float],
    'longitude': Required[float],
}, total=False)

LumaEventResponse = ModelLumaEventDetailResponse
LumaEventParams = TypedDict('LumaEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_api_id': Required[str],
}, total=False)

LumaPlaceResponse = ModelLumaPlaceResponse
LumaPlaceParams = TypedDict('LumaPlaceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

LumaPlaceCalendarsResponse = ModelLumaPlaceCalendarsResponse
LumaPlaceCalendarsParams = TypedDict('LumaPlaceCalendarsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

LumaPlaceEventsResponse = ModelLumaPlaceEventsResponse
LumaPlaceEventsParams = TypedDict('LumaPlaceEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'place_slug': Required[str],
    'query': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaPlacesResponse = ModelLumaPlacesResponse
LumaPlacesParams = TypedDict('LumaPlacesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

LumaUserResponse = ModelLumaUserResponse
LumaUserParams = TypedDict('LumaUserParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user': Required[str],
}, total=False)

LumaUserEventsResponse = ModelLumaUserEventsResponse
LumaUserEventsParams = TypedDict('LumaUserEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user': Required[str],
    'period': NotRequired[Literal['future', 'past']],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

class LumaGroup:
    @overload
    def calendar(self, **params: Unpack[LumaCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[LumaCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[LumaCalendarDefaultParams]) -> LumaCalendarResponse: ...
    @overload
    def calendar_events(self, **params: Unpack[LumaCalendarEventsStreamParams]) -> BinaryIO: ...
    @overload
    def calendar_events(self, **params: Unpack[LumaCalendarEventsTextResponseParams]) -> str: ...
    @overload
    def calendar_events(self, **params: Unpack[LumaCalendarEventsDefaultParams]) -> LumaCalendarEventsResponse: ...
    @overload
    def categories(self, **params: Unpack[LumaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[LumaCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[LumaCategoriesDefaultParams]) -> LumaCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[LumaCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[LumaCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[LumaCategoryDefaultParams]) -> LumaCategoryResponse: ...
    @overload
    def category_events(self, **params: Unpack[LumaCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    def category_events(self, **params: Unpack[LumaCategoryEventsTextResponseParams]) -> str: ...
    @overload
    def category_events(self, **params: Unpack[LumaCategoryEventsDefaultParams]) -> LumaCategoryEventsResponse: ...
    @overload
    def discover(self, **params: Unpack[LumaDiscoverStreamParams]) -> BinaryIO: ...
    @overload
    def discover(self, **params: Unpack[LumaDiscoverTextResponseParams]) -> str: ...
    @overload
    def discover(self, **params: Unpack[LumaDiscoverDefaultParams]) -> LumaDiscoverResponse: ...
    @overload
    def event(self, **params: Unpack[LumaEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[LumaEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[LumaEventDefaultParams]) -> LumaEventResponse: ...
    @overload
    def place(self, **params: Unpack[LumaPlaceStreamParams]) -> BinaryIO: ...
    @overload
    def place(self, **params: Unpack[LumaPlaceTextResponseParams]) -> str: ...
    @overload
    def place(self, **params: Unpack[LumaPlaceDefaultParams]) -> LumaPlaceResponse: ...
    @overload
    def place_calendars(self, **params: Unpack[LumaPlaceCalendarsStreamParams]) -> BinaryIO: ...
    @overload
    def place_calendars(self, **params: Unpack[LumaPlaceCalendarsTextResponseParams]) -> str: ...
    @overload
    def place_calendars(self, **params: Unpack[LumaPlaceCalendarsDefaultParams]) -> LumaPlaceCalendarsResponse: ...
    @overload
    def place_events(self, **params: Unpack[LumaPlaceEventsStreamParams]) -> BinaryIO: ...
    @overload
    def place_events(self, **params: Unpack[LumaPlaceEventsTextResponseParams]) -> str: ...
    @overload
    def place_events(self, **params: Unpack[LumaPlaceEventsDefaultParams]) -> LumaPlaceEventsResponse: ...
    @overload
    def places(self, **params: Unpack[LumaPlacesStreamParams]) -> BinaryIO: ...
    @overload
    def places(self, **params: Unpack[LumaPlacesTextResponseParams]) -> str: ...
    @overload
    def places(self, **params: Unpack[LumaPlacesDefaultParams]) -> LumaPlacesResponse: ...
    @overload
    def user(self, **params: Unpack[LumaUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[LumaUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[LumaUserDefaultParams]) -> LumaUserResponse: ...
    @overload
    def user_events(self, **params: Unpack[LumaUserEventsStreamParams]) -> BinaryIO: ...
    @overload
    def user_events(self, **params: Unpack[LumaUserEventsTextResponseParams]) -> str: ...
    @overload
    def user_events(self, **params: Unpack[LumaUserEventsDefaultParams]) -> LumaUserEventsResponse: ...

OperationId = Literal[
    'luma-calendar',
    'luma-calendar-events',
    'luma-categories',
    'luma-category',
    'luma-category-events',
    'luma-discover',
    'luma-event',
    'luma-place',
    'luma-place-calendars',
    'luma-place-events',
    'luma-places',
    'luma-user',
    'luma-user-events',
]

class CrawloraClient:
    luma: LumaGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-calendar'],
        params: LumaCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-calendar-events'],
        params: LumaCalendarEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCalendarEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-categories'],
        params: LumaCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-category'],
        params: LumaCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-category-events'],
        params: LumaCategoryEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCategoryEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-discover'],
        params: LumaDiscoverParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaDiscoverResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-event'],
        params: LumaEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-place'],
        params: LumaPlaceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaPlaceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-place-calendars'],
        params: LumaPlaceCalendarsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaPlaceCalendarsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-place-events'],
        params: LumaPlaceEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaPlaceEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-places'],
        params: LumaPlacesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaPlacesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-user'],
        params: LumaUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaUserResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['luma-user-events'],
        params: LumaUserEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaUserEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-calendar'],
        params: LumaCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-calendar-events'],
        params: LumaCalendarEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCalendarEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-categories'],
        params: LumaCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-category'],
        params: LumaCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-category-events'],
        params: LumaCategoryEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaCategoryEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-discover'],
        params: LumaDiscoverParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaDiscoverResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-event'],
        params: LumaEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-place'],
        params: LumaPlaceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaPlaceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-place-calendars'],
        params: LumaPlaceCalendarsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaPlaceCalendarsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-place-events'],
        params: LumaPlaceEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaPlaceEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-places'],
        params: LumaPlacesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaPlacesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-user'],
        params: LumaUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaUserResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['luma-user-events'],
        params: LumaUserEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LumaUserEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class LumaClient(CrawloraClient):
    def __enter__(self) -> LumaClient: ...
    @overload
    def calendar(self, **params: Unpack[LumaCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[LumaCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[LumaCalendarDefaultParams]) -> LumaCalendarResponse: ...
    @overload
    def calendar_events(self, **params: Unpack[LumaCalendarEventsStreamParams]) -> BinaryIO: ...
    @overload
    def calendar_events(self, **params: Unpack[LumaCalendarEventsTextResponseParams]) -> str: ...
    @overload
    def calendar_events(self, **params: Unpack[LumaCalendarEventsDefaultParams]) -> LumaCalendarEventsResponse: ...
    @overload
    def categories(self, **params: Unpack[LumaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[LumaCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[LumaCategoriesDefaultParams]) -> LumaCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[LumaCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[LumaCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[LumaCategoryDefaultParams]) -> LumaCategoryResponse: ...
    @overload
    def category_events(self, **params: Unpack[LumaCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    def category_events(self, **params: Unpack[LumaCategoryEventsTextResponseParams]) -> str: ...
    @overload
    def category_events(self, **params: Unpack[LumaCategoryEventsDefaultParams]) -> LumaCategoryEventsResponse: ...
    @overload
    def discover(self, **params: Unpack[LumaDiscoverStreamParams]) -> BinaryIO: ...
    @overload
    def discover(self, **params: Unpack[LumaDiscoverTextResponseParams]) -> str: ...
    @overload
    def discover(self, **params: Unpack[LumaDiscoverDefaultParams]) -> LumaDiscoverResponse: ...
    @overload
    def event(self, **params: Unpack[LumaEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[LumaEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[LumaEventDefaultParams]) -> LumaEventResponse: ...
    @overload
    def place(self, **params: Unpack[LumaPlaceStreamParams]) -> BinaryIO: ...
    @overload
    def place(self, **params: Unpack[LumaPlaceTextResponseParams]) -> str: ...
    @overload
    def place(self, **params: Unpack[LumaPlaceDefaultParams]) -> LumaPlaceResponse: ...
    @overload
    def place_calendars(self, **params: Unpack[LumaPlaceCalendarsStreamParams]) -> BinaryIO: ...
    @overload
    def place_calendars(self, **params: Unpack[LumaPlaceCalendarsTextResponseParams]) -> str: ...
    @overload
    def place_calendars(self, **params: Unpack[LumaPlaceCalendarsDefaultParams]) -> LumaPlaceCalendarsResponse: ...
    @overload
    def place_events(self, **params: Unpack[LumaPlaceEventsStreamParams]) -> BinaryIO: ...
    @overload
    def place_events(self, **params: Unpack[LumaPlaceEventsTextResponseParams]) -> str: ...
    @overload
    def place_events(self, **params: Unpack[LumaPlaceEventsDefaultParams]) -> LumaPlaceEventsResponse: ...
    @overload
    def places(self, **params: Unpack[LumaPlacesStreamParams]) -> BinaryIO: ...
    @overload
    def places(self, **params: Unpack[LumaPlacesTextResponseParams]) -> str: ...
    @overload
    def places(self, **params: Unpack[LumaPlacesDefaultParams]) -> LumaPlacesResponse: ...
    @overload
    def user(self, **params: Unpack[LumaUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[LumaUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[LumaUserDefaultParams]) -> LumaUserResponse: ...
    @overload
    def user_events(self, **params: Unpack[LumaUserEventsStreamParams]) -> BinaryIO: ...
    @overload
    def user_events(self, **params: Unpack[LumaUserEventsTextResponseParams]) -> str: ...
    @overload
    def user_events(self, **params: Unpack[LumaUserEventsDefaultParams]) -> LumaUserEventsResponse: ...

class AsyncLumaClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncLumaClient: ...
    luma: _AsyncLumaGroup
    @overload
    async def calendar(self, **params: Unpack[LumaCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[LumaCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[LumaCalendarDefaultParams]) -> LumaCalendarResponse: ...
    @overload
    async def calendar_events(self, **params: Unpack[LumaCalendarEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar_events(self, **params: Unpack[LumaCalendarEventsTextResponseParams]) -> str: ...
    @overload
    async def calendar_events(self, **params: Unpack[LumaCalendarEventsDefaultParams]) -> LumaCalendarEventsResponse: ...
    @overload
    async def categories(self, **params: Unpack[LumaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[LumaCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[LumaCategoriesDefaultParams]) -> LumaCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[LumaCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[LumaCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[LumaCategoryDefaultParams]) -> LumaCategoryResponse: ...
    @overload
    async def category_events(self, **params: Unpack[LumaCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_events(self, **params: Unpack[LumaCategoryEventsTextResponseParams]) -> str: ...
    @overload
    async def category_events(self, **params: Unpack[LumaCategoryEventsDefaultParams]) -> LumaCategoryEventsResponse: ...
    @overload
    async def discover(self, **params: Unpack[LumaDiscoverStreamParams]) -> BinaryIO: ...
    @overload
    async def discover(self, **params: Unpack[LumaDiscoverTextResponseParams]) -> str: ...
    @overload
    async def discover(self, **params: Unpack[LumaDiscoverDefaultParams]) -> LumaDiscoverResponse: ...
    @overload
    async def event(self, **params: Unpack[LumaEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[LumaEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[LumaEventDefaultParams]) -> LumaEventResponse: ...
    @overload
    async def place(self, **params: Unpack[LumaPlaceStreamParams]) -> BinaryIO: ...
    @overload
    async def place(self, **params: Unpack[LumaPlaceTextResponseParams]) -> str: ...
    @overload
    async def place(self, **params: Unpack[LumaPlaceDefaultParams]) -> LumaPlaceResponse: ...
    @overload
    async def place_calendars(self, **params: Unpack[LumaPlaceCalendarsStreamParams]) -> BinaryIO: ...
    @overload
    async def place_calendars(self, **params: Unpack[LumaPlaceCalendarsTextResponseParams]) -> str: ...
    @overload
    async def place_calendars(self, **params: Unpack[LumaPlaceCalendarsDefaultParams]) -> LumaPlaceCalendarsResponse: ...
    @overload
    async def place_events(self, **params: Unpack[LumaPlaceEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def place_events(self, **params: Unpack[LumaPlaceEventsTextResponseParams]) -> str: ...
    @overload
    async def place_events(self, **params: Unpack[LumaPlaceEventsDefaultParams]) -> LumaPlaceEventsResponse: ...
    @overload
    async def places(self, **params: Unpack[LumaPlacesStreamParams]) -> BinaryIO: ...
    @overload
    async def places(self, **params: Unpack[LumaPlacesTextResponseParams]) -> str: ...
    @overload
    async def places(self, **params: Unpack[LumaPlacesDefaultParams]) -> LumaPlacesResponse: ...
    @overload
    async def user(self, **params: Unpack[LumaUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[LumaUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[LumaUserDefaultParams]) -> LumaUserResponse: ...
    @overload
    async def user_events(self, **params: Unpack[LumaUserEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_events(self, **params: Unpack[LumaUserEventsTextResponseParams]) -> str: ...
    @overload
    async def user_events(self, **params: Unpack[LumaUserEventsDefaultParams]) -> LumaUserEventsResponse: ...

class _AsyncLumaGroup:
    @overload
    async def calendar(self, **params: Unpack[LumaCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[LumaCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[LumaCalendarDefaultParams]) -> LumaCalendarResponse: ...
    @overload
    async def calendar_events(self, **params: Unpack[LumaCalendarEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar_events(self, **params: Unpack[LumaCalendarEventsTextResponseParams]) -> str: ...
    @overload
    async def calendar_events(self, **params: Unpack[LumaCalendarEventsDefaultParams]) -> LumaCalendarEventsResponse: ...
    @overload
    async def categories(self, **params: Unpack[LumaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[LumaCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[LumaCategoriesDefaultParams]) -> LumaCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[LumaCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[LumaCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[LumaCategoryDefaultParams]) -> LumaCategoryResponse: ...
    @overload
    async def category_events(self, **params: Unpack[LumaCategoryEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_events(self, **params: Unpack[LumaCategoryEventsTextResponseParams]) -> str: ...
    @overload
    async def category_events(self, **params: Unpack[LumaCategoryEventsDefaultParams]) -> LumaCategoryEventsResponse: ...
    @overload
    async def discover(self, **params: Unpack[LumaDiscoverStreamParams]) -> BinaryIO: ...
    @overload
    async def discover(self, **params: Unpack[LumaDiscoverTextResponseParams]) -> str: ...
    @overload
    async def discover(self, **params: Unpack[LumaDiscoverDefaultParams]) -> LumaDiscoverResponse: ...
    @overload
    async def event(self, **params: Unpack[LumaEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[LumaEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[LumaEventDefaultParams]) -> LumaEventResponse: ...
    @overload
    async def place(self, **params: Unpack[LumaPlaceStreamParams]) -> BinaryIO: ...
    @overload
    async def place(self, **params: Unpack[LumaPlaceTextResponseParams]) -> str: ...
    @overload
    async def place(self, **params: Unpack[LumaPlaceDefaultParams]) -> LumaPlaceResponse: ...
    @overload
    async def place_calendars(self, **params: Unpack[LumaPlaceCalendarsStreamParams]) -> BinaryIO: ...
    @overload
    async def place_calendars(self, **params: Unpack[LumaPlaceCalendarsTextResponseParams]) -> str: ...
    @overload
    async def place_calendars(self, **params: Unpack[LumaPlaceCalendarsDefaultParams]) -> LumaPlaceCalendarsResponse: ...
    @overload
    async def place_events(self, **params: Unpack[LumaPlaceEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def place_events(self, **params: Unpack[LumaPlaceEventsTextResponseParams]) -> str: ...
    @overload
    async def place_events(self, **params: Unpack[LumaPlaceEventsDefaultParams]) -> LumaPlaceEventsResponse: ...
    @overload
    async def places(self, **params: Unpack[LumaPlacesStreamParams]) -> BinaryIO: ...
    @overload
    async def places(self, **params: Unpack[LumaPlacesTextResponseParams]) -> str: ...
    @overload
    async def places(self, **params: Unpack[LumaPlacesDefaultParams]) -> LumaPlacesResponse: ...
    @overload
    async def user(self, **params: Unpack[LumaUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[LumaUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[LumaUserDefaultParams]) -> LumaUserResponse: ...
    @overload
    async def user_events(self, **params: Unpack[LumaUserEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_events(self, **params: Unpack[LumaUserEventsTextResponseParams]) -> str: ...
    @overload
    async def user_events(self, **params: Unpack[LumaUserEventsDefaultParams]) -> LumaUserEventsResponse: ...

LumaCalendarDefaultParams = TypedDict('LumaCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

LumaCalendarTextResponseParams = TypedDict('LumaCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

LumaCalendarStreamParams = TypedDict('LumaCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

LumaCalendarEventsDefaultParams = TypedDict('LumaCalendarEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'calendar_api_id': Required[str],
    'period': NotRequired[Literal['future', 'past', 'specific']],
    'after': NotRequired[str],
    'before': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaCalendarEventsTextResponseParams = TypedDict('LumaCalendarEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'calendar_api_id': Required[str],
    'period': NotRequired[Literal['future', 'past', 'specific']],
    'after': NotRequired[str],
    'before': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaCalendarEventsStreamParams = TypedDict('LumaCalendarEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'calendar_api_id': Required[str],
    'period': NotRequired[Literal['future', 'past', 'specific']],
    'after': NotRequired[str],
    'before': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaCategoriesDefaultParams = TypedDict('LumaCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LumaCategoriesTextResponseParams = TypedDict('LumaCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LumaCategoriesStreamParams = TypedDict('LumaCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LumaCategoryDefaultParams = TypedDict('LumaCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[Literal['family', 'books', 'games', 'tech', 'food', 'ai', 'running', 'arts', 'climate', 'fitness', 'wellness', 'crypto']],
}, total=False)

LumaCategoryTextResponseParams = TypedDict('LumaCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[Literal['family', 'books', 'games', 'tech', 'food', 'ai', 'running', 'arts', 'climate', 'fitness', 'wellness', 'crypto']],
}, total=False)

LumaCategoryStreamParams = TypedDict('LumaCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[Literal['family', 'books', 'games', 'tech', 'food', 'ai', 'running', 'arts', 'climate', 'fitness', 'wellness', 'crypto']],
}, total=False)

LumaCategoryEventsDefaultParams = TypedDict('LumaCategoryEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[Literal['family', 'books', 'games', 'tech', 'food', 'ai', 'running', 'arts', 'climate', 'fitness', 'wellness', 'crypto']],
    'query': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

LumaCategoryEventsTextResponseParams = TypedDict('LumaCategoryEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[Literal['family', 'books', 'games', 'tech', 'food', 'ai', 'running', 'arts', 'climate', 'fitness', 'wellness', 'crypto']],
    'query': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

LumaCategoryEventsStreamParams = TypedDict('LumaCategoryEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[Literal['family', 'books', 'games', 'tech', 'food', 'ai', 'running', 'arts', 'climate', 'fitness', 'wellness', 'crypto']],
    'query': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

LumaDiscoverDefaultParams = TypedDict('LumaDiscoverDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'latitude': Required[float],
    'longitude': Required[float],
}, total=False)

LumaDiscoverTextResponseParams = TypedDict('LumaDiscoverTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'latitude': Required[float],
    'longitude': Required[float],
}, total=False)

LumaDiscoverStreamParams = TypedDict('LumaDiscoverStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'latitude': Required[float],
    'longitude': Required[float],
}, total=False)

LumaEventDefaultParams = TypedDict('LumaEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_api_id': Required[str],
}, total=False)

LumaEventTextResponseParams = TypedDict('LumaEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_api_id': Required[str],
}, total=False)

LumaEventStreamParams = TypedDict('LumaEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_api_id': Required[str],
}, total=False)

LumaPlaceDefaultParams = TypedDict('LumaPlaceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

LumaPlaceTextResponseParams = TypedDict('LumaPlaceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

LumaPlaceStreamParams = TypedDict('LumaPlaceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

LumaPlaceCalendarsDefaultParams = TypedDict('LumaPlaceCalendarsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

LumaPlaceCalendarsTextResponseParams = TypedDict('LumaPlaceCalendarsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

LumaPlaceCalendarsStreamParams = TypedDict('LumaPlaceCalendarsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

LumaPlaceEventsDefaultParams = TypedDict('LumaPlaceEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'place_slug': Required[str],
    'query': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaPlaceEventsTextResponseParams = TypedDict('LumaPlaceEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'place_slug': Required[str],
    'query': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaPlaceEventsStreamParams = TypedDict('LumaPlaceEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'place_slug': Required[str],
    'query': NotRequired[str],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaPlacesDefaultParams = TypedDict('LumaPlacesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

LumaPlacesTextResponseParams = TypedDict('LumaPlacesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

LumaPlacesStreamParams = TypedDict('LumaPlacesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

LumaUserDefaultParams = TypedDict('LumaUserDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user': Required[str],
}, total=False)

LumaUserTextResponseParams = TypedDict('LumaUserTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user': Required[str],
}, total=False)

LumaUserStreamParams = TypedDict('LumaUserStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user': Required[str],
}, total=False)

LumaUserEventsDefaultParams = TypedDict('LumaUserEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user': Required[str],
    'period': NotRequired[Literal['future', 'past']],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaUserEventsTextResponseParams = TypedDict('LumaUserEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user': Required[str],
    'period': NotRequired[Literal['future', 'past']],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)

LumaUserEventsStreamParams = TypedDict('LumaUserEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user': Required[str],
    'period': NotRequired[Literal['future', 'past']],
    'pagination_limit': NotRequired[int],
    'pagination_cursor': NotRequired[str],
}, total=False)
