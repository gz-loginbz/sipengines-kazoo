# SipEngines ACDC Fork Security Analysis

Using the [Gemini Security MCP Server](https://github.com/gemini-cli-extensions/security/tree/main)
we analyzed the SipEngines patch or the itleve3 branch through tag release
`p29`. The following findings were offered for remediation.  A code analysis of
this entire kazoo repository was not performed.

## Newly Introduced Vulnerabilities

### 1. SSRF via AMQP bus injection;

**Vulnerability:** Server-Side Request Forgery (SSRF)

**Severity:** High

**Location:** `applications/acdc/src/acdc_agent_fsm.erl`, line `735`

**Line Content:** `CDRUrl = cdr_url(JObj),` and `RecordingUrl = recording_url(JObj),`

**Description:** The `cdr_url` and `recording_url` functions extract a URL from
the `JObj` which is received from an AMQP message. This URL is later used to
make an HTTP request in `acdc_recordings_sup`. If an attacker can publish a
crafted AMQP message, they can control the URL and force the server to make
requests to arbitrary internal or external resources.

**Recommendation:** Validate the URL against a strict allow-list of trusted domains.

### 2. Unvalidated Call Forwarding via AMQP bus injection;

**Vulnerability:** Unvalidated Call Forwarding

**Severity:** High

**Location:** `applications/acdc/src/acdc_agent_listener.erl`, line `1112`

**Line Content:** `Extension = kapps_call:custom_channel_var(<<"Callback-Number">>, Call),`

**Description:** The `do_originate_callback_return` function uses the
`Callback-Number` from the call's custom channel variables to originate a new
call. This `Callback-Number` is sourced from the `Callback-Details` field of a
`member_connect_win` AMQP message. An attacker who can publish a crafted AMQP
message can control this number and cause the system to make calls to arbitrary
numbers, leading to potential toll fraud.

**Recommendation:** Validate the `Callback-Number` against a list of allowed
destinations or implement a policy to restrict where calls can be forwarded.
