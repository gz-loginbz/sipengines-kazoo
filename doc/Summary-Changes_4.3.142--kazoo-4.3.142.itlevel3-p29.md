## ChangeLog: 4.3.142 -> itlevel3-p29

### New or Changed Functionality

#### `applications/acdc`
- **Skills-Based Routing:** Agents can now be assigned specific skills, and queues can be configured with a "skills_based_round_robin" strategy to route calls only to agents possessing the required skills.
- **Callbacks:** A feature has been added to allow a caller to request a callback instead of waiting in the queue. The system will then call them back when they reach the front of the line.
- **Call Priority:** Calls can now be assigned a priority level, allowing higher-priority calls to jump ahead in the queue.
- **Enhanced Statistics and Status:** The statistics gathering for agents and queues has been significantly overhauled. This includes more detailed call records, agent status history, and call summaries. New API endpoints under `/agents/stats_summary` and `/queues/stats_summary` have been introduced to expose this data.
- **New Callflow Actions:**
    - `acdc_agent_availability`: Checks if agents are available for a queue before placing a call.
    - `acdc_wait_time`: Branches a callflow based on the average wait time for a queue.
    - `acdc_required_skills`: Allows for adding or removing required skills for a call dynamically within a callflow.
- **Announcements:** Queues can now be configured to play announcements to callers, informing them of their position in the queue and the estimated wait time.
- **Agent Experience:**
    - Agents can now provide a reason (`alias`) for pausing.
    - An API has been added to allow an agent to end their "wrap-up" time early.
- **Documentation:** A significant amount of new documentation has been added for the `acdc` application, covering its architecture, features, maintenance commands, and statistics.

#### `applications/crossbar`
- **Schema Updates:** The database schemas for `users` and `queues` have been updated to support the new ACDC features, adding fields for `acdc_agent_priority`, `acdc_skills`, and queue `strategy`.
- **API Updates:** The `cb_agents` and `cb_queues` modules have been updated to expose the new, more detailed statistics and summaries from the `acdc` application.
- **New Schemas:** JSON schemas for the new `acdc` callflow modules (`acdc_agent_availability`, `acdc_required_skills`, etc.) have been added.

#### `applications/stepswitch`
- **CNAM Configuration:** The CNAM (Caller ID Name) provider logic has been updated to be more flexible, allowing configuration to be set at the account or reseller level, rather than only system-wide.

#### `core/kazoo_number_manager`
- **Carrier Modules:** There has been a major change in supported carriers. A large number of existing carrier modules have been removed, and a new module for `thinq` has been added.

#### Other Applications & Core Components
- **`ananke`:** The callback scheduling application has seen minor updates.
- **`blackhole`:** New modules have been added to support broadcasting `acdc` events over websockets.
- **`teletype`:** A new template for sending missed call notifications via SMS has been added.
- **`kazoo_documents`:** The `kzd_cdrs` module now includes functions to export CDRs to various formats.
- **`kazoo_services`:** The logic for calculating service quantities has been updated to include new billable items for agents and call recording.

### Removed Functionality

#### applications/acdc
- The CircleCI configuration file (`.circleci/config.yml`) for the `acdc` application has been deleted.
- Some troubleshooting documentation was removed from `troubleshooting.md`.

#### applications/tasks
- The `kt_compactor` module and its related CouchDB view, which handled database compaction, have been removed.

#### core/kazoo_number_manager
- A significant number of carrier integration modules have been removed from the codebase, including `didww`, `flowroute`, `inteliquent`, `level3`, `o1`, `peerless`, `verizon`, `voxbone`, and others.
