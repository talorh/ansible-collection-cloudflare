#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: waiting_room
short_description: Manage Cloudflare waiting rooms
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Puts visitors in a queue when a page gets more traffic than it can handle.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  zone_id:
    description:
      - The ID or name of the zone.
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
    required: true
  id:
    description:
      - The ID of an existing waiting room.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  additional_routes:
    description:
      - Only available for the Waiting Room Advanced subscription. Additional hostname and path combinations
        to which this waiting room will be applied. There is an implied wildcard at the end of the path. The
        hostname and path combination must be unique to this and all other waiting rooms.
    type: list
    elements: dict
    suboptions:
      host:
        description:
          - The hostname to which this waiting room will be applied (no wildcards). The hostname must be the
            primary domain, subdomain, or custom hostname (if using SSL for SaaS) of this zone. Please do not
            include the scheme (http:// or https://).
        type: str
      path:
        description:
          - Sets the path within the host to enable the waiting room on. The waiting room will be enabled for
            all subpaths as well. If there are two waiting rooms on the same subpath, the waiting room for the
            most specific path will be chosen. Wildcards and query parameters are not supported.
          - Cloudflare uses V(/) if you never set it.
        type: str
  cookie_attributes:
    description:
      - Configures cookie attributes for the waiting room cookie. This encrypted cookie stores a user's status
        in the waiting room, such as queue position.
    type: dict
    suboptions:
      samesite:
        description:
          - Configures the SameSite attribute on the waiting room cookie. Value V(auto) will be translated to
            V(lax) or V(none) depending if Always Use HTTPS is enabled. Note that when using value V(none),
            the secure attribute cannot be set to V(never).
        type: str
        choices:
          - auto
          - lax
          - none
          - strict
      secure:
        description:
          - Configures the Secure attribute on the waiting room cookie. Value V(always) indicates that the
            Secure attribute will be set in the Set-Cookie header, V(never) indicates that the Secure
            attribute will not be set, and V(auto) will set the Secure attribute depending if Always Use HTTPS
            is enabled.
        type: str
        choices:
          - auto
          - always
          - never
  cookie_suffix:
    description:
      - Appends a '_' + a custom suffix to the end of Cloudflare Waiting Room's cookie name(__cf_waitingroom).
        If O(cookie_suffix) is "abcd", the cookie name will be V(__cf_waitingroom_abcd). This field is
        required if using O(additional_routes).
    type: str
  custom_page_html:
    description:
      - 'Only available for the Waiting Room Advanced subscription. This is a template html file that will be
        rendered at the edge. If no custom_page_html is provided, the default waiting room will be used. The
        template is based on mustache ( U(https://mustache.github.io/) ). There are several variables that are
        evaluated by the Cloudflare edge:'
      - 1. {{V(waitTimeKnown)}} Acts like a boolean value that indicates the behavior to take when wait time
        is not available, for instance when queue_all is true.
      - '2. {{V(waitTimeFormatted)}} Estimated wait time for the user. For example, five minutes.
        Alternatively, you can use:'
      - 3. {{V(waitTime)}} Number of minutes of estimated wait for a user.
      - 4. {{V(waitTimeHours)}} Number of hours of estimated wait for a user ("Math.floor(waitTime/60)").
      - 5. {{V(waitTimeHourMinutes)}} Number of minutes above the V(waitTimeHours) value (V(waitTime%60)).
      - 6. {{V(queueIsFull)}} Changes to true when no more people can be added to the queue.
      - To view the full list of variables, look at the V(cfWaitingRoom) object described under the
        O(json_response_enabled) property in other Waiting Room API calls.
    type: str
  default_template_language:
    description:
      - The language of the default page template. If no default_template_language is provided, then V(en-US)
        (English) will be used.
    type: str
    choices:
      - en-US
      - es-ES
      - de-DE
      - fr-FR
      - it-IT
      - ja-JP
      - ko-KR
      - pt-BR
      - zh-CN
      - zh-TW
      - nl-NL
      - pl-PL
      - id-ID
      - tr-TR
      - ar-EG
      - ru-RU
      - fa-IR
      - bg-BG
      - hr-HR
      - cs-CZ
      - da-DK
      - fi-FI
      - lt-LT
      - lv-LV
      - ms-MY
      - nb-NO
      - ro-RO
      - el-GR
      - he-IL
      - hi-IN
      - hu-HU
      - sr-BA
      - sk-SK
      - sl-SI
      - sv-SE
      - tl-PH
      - th-TH
      - uk-UA
      - vi-VN
  description:
    description:
      - A note that you can use to add more details about the waiting room.
    type: str
  disable_session_renewal:
    description:
      - Only available for the Waiting Room Advanced subscription. Disables automatic renewal of session
        cookies. If V(true), an accepted user will have session_duration minutes to browse the site. After
        that, they will have to go through the waiting room again. If V(false), a user's session cookie will
        be automatically renewed on every request.
    type: bool
  enabled_origin_commands:
    description:
      - A list of enabled origin commands.
    type: list
    elements: str
    choices:
      - revoke
  host:
    description:
      - The hostname to protect.
      - Required when the object doesn't exist yet.
    type: str
  json_response_enabled:
    description:
      - 'Only available for the Waiting Room Advanced subscription. If V(true), requests to the waiting room
        with the header V(Accept: application/json) will receive a JSON response object with information on
        the user''s status in the waiting room as opposed to the configured static HTML page. This JSON
        response object has one property V(cfWaitingRoom) which is an object containing the following fields:'
      - '1. V(inWaitingRoom): Boolean indicating if the user is in the waiting room (always true).'
      - '2. V(waitTimeKnown): Boolean indicating if the current estimated wait times are accurate. If false,
        they are not available.'
      - '3. V(waitTime): Valid only when V(waitTimeKnown) is true. Integer indicating the current estimated
        time in minutes the user will wait in the waiting room. When V(queueingMethod) is random, this is set
        to V(waitTime50Percentile).'
      - '4. V(waitTime25Percentile): Valid only when V(queueingMethod) is random and V(waitTimeKnown) is true.
        Integer indicating the current estimated maximum wait time for the 25% of users that gain entry the
        fastest (25th percentile).'
      - '5. V(waitTime50Percentile): Valid only when V(queueingMethod) is random and V(waitTimeKnown) is true.
        Integer indicating the current estimated maximum wait time for the 50% of users that gain entry the
        fastest (50th percentile). In other words, half of the queued users are expected to let into the
        origin website before V(waitTime50Percentile) and half are expected to be let in after it.'
      - '6. V(waitTime75Percentile): Valid only when V(queueingMethod) is random and V(waitTimeKnown) is true.
        Integer indicating the current estimated maximum wait time for the 75% of users that gain entry the
        fastest (75th percentile).'
      - '7. V(waitTimeFormatted): String displaying the V(waitTime) formatted in English for users. If
        V(waitTimeKnown) is false, V(waitTimeFormatted) will display unavailable.'
      - '8. V(queueIsFull): Boolean indicating if the waiting room''s queue is currently full and not
        accepting new users at the moment.'
      - '9. V(queueAll): Boolean indicating if all users will be queued in the waiting room and no one will be
        let into the origin website.'
      - '10. V(lastUpdated): String displaying the timestamp as an ISO 8601 string of the user''s last attempt
        to leave the waiting room and be let into the origin website. The user is able to make another attempt
        after V(refreshIntervalSeconds) past this time. If the user makes a request too soon, it will be
        ignored and V(lastUpdated) will not change.'
      - '11. V(refreshIntervalSeconds): Integer indicating the number of seconds after V(lastUpdated) until
        the user is able to make another attempt to leave the waiting room and be let into the origin website.
        When the V(queueingMethod) is V(reject), there is no specified refresh time —\_it will always be zero.'
      - '12. V(queueingMethod): The queueing method currently used by the waiting room. It is either fifo,
        random, passthrough, or reject.'
      - '13. V(isFIFOQueue): Boolean indicating if the waiting room uses a FIFO (First-In-First-Out) queue.'
      - '14. V(isRandomQueue): Boolean indicating if the waiting room uses a Random queue where users gain
        access randomly.'
      - '15. V(isPassthroughQueue): Boolean indicating if the waiting room uses a passthrough queue. Keep in
        mind that when passthrough is enabled, this JSON response will only exist when V(queueAll) is true or
        V(isEventPrequeueing) is true because in all other cases requests will go directly to the origin.'
      - '16. V(isRejectQueue): Boolean indicating if the waiting room uses a reject queue.'
      - '17. V(isEventActive): Boolean indicating if an event is currently occurring. Events are able to
        change a waiting room''s behavior during a specified period of time. For additional information, look
        at the event properties V(prequeue_start_time), V(event_start_time), and V(event_end_time) in the
        documentation for creating waiting room events. Events are considered active between these start and
        end times, as well as during the prequeueing period if it exists.'
      - '18. V(isEventPrequeueing): Valid only when V(isEventActive) is true. Boolean indicating if an event
        is currently prequeueing users before it starts.'
      - '19. V(timeUntilEventStart): Valid only when V(isEventPrequeueing) is true. Integer indicating the
        number of minutes until the event starts.'
      - '20. V(timeUntilEventStartFormatted): String displaying the V(timeUntilEventStart) formatted in
        English for users. If V(isEventPrequeueing) is false, V(timeUntilEventStartFormatted) will display
        unavailable.'
      - '21. V(timeUntilEventEnd): Valid only when V(isEventActive) is true. Integer indicating the number of
        minutes until the event ends.'
      - '22. V(timeUntilEventEndFormatted): String displaying the V(timeUntilEventEnd) formatted in English
        for users. If V(isEventActive) is false, V(timeUntilEventEndFormatted) will display unavailable.'
      - '23. V(shuffleAtEventStart): Valid only when V(isEventActive) is true. Boolean indicating if the users
        in the prequeue are shuffled randomly when the event starts.'
      - '24. V(turnstile): Empty when turnstile isn''t enabled. String displaying an html tag to display the
        Turnstile widget. Please add the V({{{turnstile}}}) tag to the V(custom_html) template to ensure the
        Turnstile widget appears.'
      - '25. V(infiniteQueue): Boolean indicating whether the response is for a user in the infinite queue.'
      - 'An example cURL to a waiting room could be:'
      - 'Curl -X GET "https://example.com/waitingroom" \ -H "Accept: application/json".'
      - 'If O(json_response_enabled) is true and the request hits the waiting room, an example JSON response
        when V(queueingMethod) is fifo and no event is active could be:'
      - '{ "cfWaitingRoom": { "inWaitingRoom": true, "waitTimeKnown": true, "waitTime": 10,
        "waitTime25Percentile": 0, "waitTime50Percentile": 0, "waitTime75Percentile": 0, "waitTimeFormatted":
        "10 minutes", "queueIsFull": false, "queueAll": false, "lastUpdated": "2020-08-03T23:46:00.000Z",
        "refreshIntervalSeconds": 20, "queueingMethod": "fifo", "isFIFOQueue": true, "isRandomQueue": false,
        "isPassthroughQueue": false, "isRejectQueue": false, "isEventActive": false, "isEventPrequeueing":
        false, "timeUntilEventStart": 0, "timeUntilEventStartFormatted": "unavailable", "timeUntilEventEnd":
        0, "timeUntilEventEndFormatted": "unavailable", "shuffleAtEventStart": false } }.'
      - 'If O(json_response_enabled) is true and the request hits the waiting room, an example JSON response
        when V(queueingMethod) is random and an event is active could be:'
      - '{ "cfWaitingRoom": { "inWaitingRoom": true, "waitTimeKnown": true, "waitTime": 10,
        "waitTime25Percentile": 5, "waitTime50Percentile": 10, "waitTime75Percentile": 15,
        "waitTimeFormatted": "5 minutes to 15 minutes", "queueIsFull": false, "queueAll": false,
        "lastUpdated": "2020-08-03T23:46:00.000Z", "refreshIntervalSeconds": 20, "queueingMethod": "random",
        "isFIFOQueue": false, "isRandomQueue": true, "isPassthroughQueue": false, "isRejectQueue": false,
        "isEventActive": true, "isEventPrequeueing": false, "timeUntilEventStart": 0,
        "timeUntilEventStartFormatted": "unavailable", "timeUntilEventEnd": 15, "timeUntilEventEndFormatted":
        "15 minutes", "shuffleAtEventStart": true } }.'
    type: bool
  name:
    description:
      - The name of the waiting room. Use letters, numbers, hyphens and underscores.
      - Required when the object doesn't exist yet.
    type: str
  new_users_per_minute:
    description:
      - Sets the number of new users that will be let into the route every minute. This value is used as
        baseline for the number of users that are let in per minute. So it is possible that there is a little
        more or little less traffic coming to the route based on the traffic patterns at that time around the
        world.
      - Between 200 and 2147483647.
      - Required when the object doesn't exist yet.
    type: int
  path:
    description:
      - The path to protect. It also covers everything under it.
      - Cloudflare uses V(/) if you never set it.
    type: str
  queue_all:
    description:
      - If queue_all is V(true), all the traffic that is coming to a route will be sent to the waiting room.
        No new traffic can get to the route once this field is set and estimated time will become unavailable.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  queueing_method:
    description:
      - 'Sets the queueing method used by the waiting room. Changing this parameter from the default queueing
        method is only available for the Waiting Room Advanced subscription. Regardless of the queueing
        method, if O(queue_all) is enabled or an event is prequeueing, users in the waiting room will not be
        accepted to the origin. These users will always see a waiting room page that refreshes automatically.
        The valid queueing methods are:'
      - '1. V(fifo) (default): First-In-First-Out queue where customers gain access in the order they arrived.'
      - '2. V(random): Random queue where customers gain access randomly, regardless of arrival time.'
      - '3. V(passthrough): Users will pass directly through the waiting room and into the origin website. As
        a result, any configured limits will not be respected while this is enabled. This method can be used
        as an alternative to disabling a waiting room (with O(suspended)) so that analytics are still
        reported. This can be used if you wish to allow all traffic normally, but want to restrict traffic
        during a waiting room event, or vice versa.'
      - '4. V(reject): Users will be immediately rejected from the waiting room. As a result, no users will
        reach the origin website while this is enabled. This can be used if you wish to reject all traffic
        while performing maintenance, block traffic during a specified period of time (an event), or block
        traffic while events are not occurring. Consider a waiting room used for vaccine distribution that
        only allows traffic during sign-up events, and otherwise blocks all traffic. For this case, the
        waiting room uses V(reject), and its events override this with V(fifo), V(random), or V(passthrough).
        When this queueing method is enabled and neither V(queueAll) is enabled nor an event is prequeueing,
        the waiting room page will not refresh automatically.'
    type: str
    choices:
      - fifo
      - random
      - passthrough
      - reject
  queueing_status_code:
    description:
      - HTTP status code returned to a user while in the queue.
      - Cloudflare uses V(200) if you never set it.
    type: int
    choices:
      - 200
      - 202
      - 429
  session_duration:
    description:
      - Lifetime of a cookie (in minutes) set by Cloudflare for users who get access to the route. If a user
        is not seen by Cloudflare again in that time period, they will be treated as a new user that visits
        the route.
      - Between 1 and 30.
      - Cloudflare uses V(5) if you never set it.
    type: int
  suspended:
    description:
      - Suspends or allows traffic going to the waiting room. If set to V(true), the traffic will not go to
        the waiting room.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  total_active_users:
    description:
      - Sets the total number of active user sessions on the route at a point in time. A route is a
        combination of host and path on which a waiting room is available. This value is used as a baseline
        for the total number of active user sessions on the route. It is possible to have a situation where
        there are more or less active users sessions on the route based on the traffic patterns at that time
        around the world.
      - Between 200 and 2147483647.
      - Required when the object doesn't exist yet.
    type: int
  turnstile_action:
    description:
      - Which action to take when a bot is detected using Turnstile. V(log) will have no impact on queueing
        behavior, simply keeping track of how many bots are detected in Waiting Room Analytics.
        V(infinite_queue) will send bots to a false queueing state, where they will never reach your origin.
        V(infinite_queue) requires Advanced Waiting Room.
    type: str
    choices:
      - log
      - infinite_queue
  turnstile_mode:
    description:
      - Which Turnstile widget type to use for detecting bot traffic. See L(the Turnstile documentation,
        https://developers.cloudflare.com/turnstile/concepts/widget/#widget-types) for the definitions of
        these widget types. Set to V(off) to disable the Turnstile integration entirely. Setting this to
        anything other than V(off) or V(invisible) requires Advanced Waiting Room.
    type: str
    choices:
      - "off"
      - invisible
      - visible_non_interactive
      - visible_managed
  match_on:
    description:
      - The options that identify an existing waiting room when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - custom_page_html
      - default_template_language
      - host
      - name
      - new_users_per_minute
      - path
      - queueing_method
      - queueing_status_code
      - session_duration
      - total_active_users
      - turnstile_action
      - turnstile_mode
    default:
      - name
  update_secrets:
    description:
      - When to send values that Cloudflare doesn't show again, such as passwords and keys.
      - With V(on_create) they are sent when the object is created, and may be sent along with other changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
  state:
    description:
      - Whether the waiting room should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Waiting Rooms Write) permission.
  - Available on these zone plans - Business, Enterprise.
seealso:
  - name: Cloudflare documentation for waiting rooms
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waiting-room/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Queue visitors to the ticket shop
  talorh.cloudflare.waiting_room:
    zone_id: example.com
    name: ticket_shop
    host: tickets.example.com
    path: /buy
    total_active_users: 2000
    new_users_per_minute: 500
    session_duration: 10
    state: present
  register: ticket_room
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - Empty when O(state=absent).
  returned: success
  type: dict
  contains:
    additional_routes:
      description:
        - Only available for the Waiting Room Advanced subscription. Additional hostname and path combinations
          to which this waiting room will be applied. There is an implied wildcard at the end of the path. The
          hostname and path combination must be unique to this and all other waiting rooms.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        host:
          description:
            - The hostname to which this waiting room will be applied (no wildcards). The hostname must be the
              primary domain, subdomain, or custom hostname (if using SSL for SaaS) of this zone. Please do
              not include the scheme (http:// or https://).
          returned: when Cloudflare returns it
          type: str
        path:
          description:
            - Sets the path within the host to enable the waiting room on. The waiting room will be enabled
              for all subpaths as well. If there are two waiting rooms on the same subpath, the waiting room
              for the most specific path will be chosen. Wildcards and query parameters are not supported.
          returned: when Cloudflare returns it
          type: str
    cookie_attributes:
      description:
        - Configures cookie attributes for the waiting room cookie. This encrypted cookie stores a user's
          status in the waiting room, such as queue position.
      returned: when Cloudflare returns it
      type: dict
      contains:
        samesite:
          description:
            - Configures the SameSite attribute on the waiting room cookie. Value V(auto) will be translated
              to V(lax) or V(none) depending if Always Use HTTPS is enabled. Note that when using value
              V(none), the secure attribute cannot be set to V(never).
          returned: when Cloudflare returns it
          type: str
        secure:
          description:
            - Configures the Secure attribute on the waiting room cookie. Value V(always) indicates that the
              Secure attribute will be set in the Set-Cookie header, V(never) indicates that the Secure
              attribute will not be set, and V(auto) will set the Secure attribute depending if Always Use
              HTTPS is enabled.
          returned: when Cloudflare returns it
          type: str
    cookie_suffix:
      description:
        - Appends a '_' + a custom suffix to the end of Cloudflare Waiting Room's cookie
          name(__cf_waitingroom). If V(cookie_suffix) is "abcd", the cookie name will be
          V(__cf_waitingroom_abcd). This field is required if using V(additional_routes).
      returned: when Cloudflare returns it
      type: str
      sample: abcd
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    custom_page_html:
      description:
        - 'Only available for the Waiting Room Advanced subscription. This is a template html file that will
          be rendered at the edge. If no custom_page_html is provided, the default waiting room will be used.
          The template is based on mustache ( U(https://mustache.github.io/) ). There are several variables
          that are evaluated by the Cloudflare edge:'
        - 1. {{V(waitTimeKnown)}} Acts like a boolean value that indicates the behavior to take when wait time
          is not available, for instance when queue_all is true.
      returned: when Cloudflare returns it
      type: str
      sample: '{{#waitTimeKnown}} {{waitTime}} mins {{/waitTimeKnown}} {{^waitTimeKnown}} Queue all enabled
        {{/waitTimeKnown}}'
    default_template_language:
      description:
        - The language of the default page template. If no default_template_language is provided, then
          V(en-US) (English) will be used.
      returned: when Cloudflare returns it
      type: str
      sample: es-ES
    description:
      description:
        - A note that you can use to add more details about the waiting room.
      returned: when Cloudflare returns it
      type: str
      sample: Production - DO NOT MODIFY
    disable_session_renewal:
      description:
        - Only available for the Waiting Room Advanced subscription. Disables automatic renewal of session
          cookies. If V(true), an accepted user will have session_duration minutes to browse the site. After
          that, they will have to go through the waiting room again. If V(false), a user's session cookie will
          be automatically renewed on every request.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    enabled_origin_commands:
      description:
        - A list of enabled origin commands.
      returned: when Cloudflare returns it
      type: list
      elements: str
    host:
      description:
        - The hostname to protect.
      returned: when Cloudflare returns it
      type: str
      sample: shop.example.com
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: 699d98642c564d2e855e9661899b7252
    json_response_enabled:
      description:
        - 'Only available for the Waiting Room Advanced subscription. If V(true), requests to the waiting room
          with the header V(Accept: application/json) will receive a JSON response object with information on
          the user''s status in the waiting room as opposed to the configured static HTML page. This JSON
          response object has one property V(cfWaitingRoom) which is an object containing the following
          fields:'
        - '1. V(inWaitingRoom): Boolean indicating if the user is in the waiting room (always true).'
      returned: when Cloudflare returns it
      type: bool
      sample: false
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - The name of the waiting room. Use letters, numbers, hyphens and underscores.
      returned: when Cloudflare returns it
      type: str
      sample: production_webinar
    new_users_per_minute:
      description:
        - Sets the number of new users that will be let into the route every minute. This value is used as
          baseline for the number of users that are let in per minute. So it is possible that there is a
          little more or little less traffic coming to the route based on the traffic patterns at that time
          around the world.
      returned: when Cloudflare returns it
      type: int
    next_event_prequeue_start_time:
      description:
        - An ISO 8601 timestamp that marks when the next event will begin queueing.
      returned: when Cloudflare returns it
      type: str
      sample: '2021-09-28T15:00:00.000Z'
    next_event_start_time:
      description:
        - An ISO 8601 timestamp that marks when the next event will start.
      returned: when Cloudflare returns it
      type: str
      sample: '2021-09-28T15:00:00.000Z'
    path:
      description:
        - The path to protect. It also covers everything under it.
      returned: when Cloudflare returns it
      type: str
      sample: /shop/checkout
    queue_all:
      description:
        - If queue_all is V(true), all the traffic that is coming to a route will be sent to the waiting room.
          No new traffic can get to the route once this field is set and estimated time will become
          unavailable.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    queueing_method:
      description:
        - 'Sets the queueing method used by the waiting room. Changing this parameter from the default
          queueing method is only available for the Waiting Room Advanced subscription. Regardless of the
          queueing method, if V(queue_all) is enabled or an event is prequeueing, users in the waiting room
          will not be accepted to the origin. These users will always see a waiting room page that refreshes
          automatically. The valid queueing methods are:'
        - '1. V(fifo) (default): First-In-First-Out queue where customers gain access in the order they
          arrived.'
      returned: when Cloudflare returns it
      type: str
      sample: fifo
    queueing_status_code:
      description:
        - HTTP status code returned to a user while in the queue.
      returned: when Cloudflare returns it
      type: int
      sample: 202
    session_duration:
      description:
        - Lifetime of a cookie (in minutes) set by Cloudflare for users who get access to the route. If a user
          is not seen by Cloudflare again in that time period, they will be treated as a new user that visits
          the route.
      returned: when Cloudflare returns it
      type: int
    suspended:
      description:
        - Suspends or allows traffic going to the waiting room. If set to V(true), the traffic will not go to
          the waiting room.
      returned: when Cloudflare returns it
      type: bool
    total_active_users:
      description:
        - Sets the total number of active user sessions on the route at a point in time. A route is a
          combination of host and path on which a waiting room is available. This value is used as a baseline
          for the total number of active user sessions on the route. It is possible to have a situation where
          there are more or less active users sessions on the route based on the traffic patterns at that time
          around the world.
      returned: when Cloudflare returns it
      type: int
    turnstile_action:
      description:
        - Which action to take when a bot is detected using Turnstile. V(log) will have no impact on queueing
          behavior, simply keeping track of how many bots are detected in Waiting Room Analytics.
          V(infinite_queue) will send bots to a false queueing state, where they will never reach your origin.
          V(infinite_queue) requires Advanced Waiting Room.
      returned: when Cloudflare returns it
      type: str
    turnstile_mode:
      description:
        - Which Turnstile widget type to use for detecting bot traffic. See L(the Turnstile documentation,
          https://developers.cloudflare.com/turnstile/concepts/widget/#widget-types) for the definitions of
          these widget types. Set to V(off) to disable the Turnstile integration entirely. Setting this to
          anything other than V(off) or V(invisible) requires Advanced Waiting Room.
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "waiting_room",
    "fields": {
        "additional_routes": {"unordered": True, "fields": {"host": {}, "path": {"default": "/"}}},
        "cookie_attributes": {"fields": {"samesite": {"nocase": True}, "secure": {"nocase": True}}},
        "cookie_suffix": {"hidden": True},
        "custom_page_html": {},
        "default_template_language": {"nocase": True},
        "description": {},
        "disable_session_renewal": {},
        "enabled_origin_commands": {"unordered": True, "nocase": True},
        "host": {"nocase": True},
        "json_response_enabled": {},
        "name": {},
        "new_users_per_minute": {},
        "path": {},
        "queue_all": {},
        "queueing_method": {"nocase": True},
        "queueing_status_code": {},
        "session_duration": {},
        "suspended": {},
        "total_active_users": {},
        "turnstile_action": {"nocase": True},
        "turnstile_mode": {"nocase": True},
    },
    "create": ["POST", "/zones/{zone_id}/waiting_rooms"],
    "read": ["GET", "/zones/{zone_id}/waiting_rooms/{id}"],
    "update": ["PUT", "/zones/{zone_id}/waiting_rooms/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/waiting_rooms/{id}"],
    "list": "/zones/{zone_id}/waiting_rooms",
    "match": ["name"],
    "required": ["host", "name", "new_users_per_minute", "total_active_users"],
    "defaults": {
        "default_template_language": "en-US",
        "disable_session_renewal": False,
        "json_response_enabled": False,
        "path": "/",
        "queue_all": False,
        "queueing_method": "fifo",
        "queueing_status_code": 200,
        "session_duration": 5,
        "suspended": False,
        "turnstile_action": "log",
        "turnstile_mode": "invisible",
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "additional_routes": dict(
        type="list",
        elements="dict",
        options={
            "host": dict(type="str"),
            "path": dict(type="str"),
        },
    ),
    "cookie_attributes": dict(
        type="dict",
        options={
            "samesite": dict(type="str", choices=["auto", "lax", "none", "strict"]),
            "secure": dict(type="str", choices=["auto", "always", "never"]),
        },
    ),
    "cookie_suffix": dict(type="str"),
    "custom_page_html": dict(type="str"),
    "default_template_language": dict(
        type="str",
        choices=[
            "en-US",
            "es-ES",
            "de-DE",
            "fr-FR",
            "it-IT",
            "ja-JP",
            "ko-KR",
            "pt-BR",
            "zh-CN",
            "zh-TW",
            "nl-NL",
            "pl-PL",
            "id-ID",
            "tr-TR",
            "ar-EG",
            "ru-RU",
            "fa-IR",
            "bg-BG",
            "hr-HR",
            "cs-CZ",
            "da-DK",
            "fi-FI",
            "lt-LT",
            "lv-LV",
            "ms-MY",
            "nb-NO",
            "ro-RO",
            "el-GR",
            "he-IL",
            "hi-IN",
            "hu-HU",
            "sr-BA",
            "sk-SK",
            "sl-SI",
            "sv-SE",
            "tl-PH",
            "th-TH",
            "uk-UA",
            "vi-VN",
        ],
    ),
    "description": dict(type="str"),
    "disable_session_renewal": dict(type="bool"),
    "enabled_origin_commands": dict(type="list", elements="str", choices=["revoke"]),
    "host": dict(type="str"),
    "json_response_enabled": dict(type="bool"),
    "name": dict(type="str"),
    "new_users_per_minute": dict(type="int"),
    "path": dict(type="str"),
    "queue_all": dict(type="bool"),
    "queueing_method": dict(type="str", choices=["fifo", "random", "passthrough", "reject"]),
    "queueing_status_code": dict(type="int", choices=[200, 202, 429]),
    "session_duration": dict(type="int"),
    "suspended": dict(type="bool"),
    "total_active_users": dict(type="int"),
    "turnstile_action": dict(type="str", choices=["log", "infinite_queue"]),
    "turnstile_mode": dict(type="str", choices=["off", "invisible", "visible_non_interactive", "visible_managed"]),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "custom_page_html",
            "default_template_language",
            "host",
            "name",
            "new_users_per_minute",
            "path",
            "queueing_method",
            "queueing_status_code",
            "session_duration",
            "total_active_users",
            "turnstile_action",
            "turnstile_mode",
        ],
        default=["name"],
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
