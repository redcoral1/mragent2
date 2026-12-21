# backend/app/models/

* [__init__.py](/files/backend/app/models/__init__.py.md) - Imports all ORM model classes so SQLAlchemy can register their relationship targets together.
* [audit_event.py](/files/backend/app/models/audit_event.py.md) - Defines the ORM record for audit events associated with a report run and optionally with a user.
* [company_fact.py](/files/backend/app/models/company_fact.py.md) - Defines the ORM record for facts collected about a company during a report run.
* [company_profile.py](/files/backend/app/models/company_profile.py.md) - Defines the database model for a user's saved company profile used by report runs.
* [evidence_item.py](/files/backend/app/models/evidence_item.py.md) - Defines database records for evidence associated with a report run.
* [feedback_issue.py](/files/backend/app/models/feedback_issue.py.md) - Defines user feedback issues recorded against report runs.
* [growth_initiative.py](/files/backend/app/models/growth_initiative.py.md) - Defines growth initiatives associated with report runs.
* [password_reset_token.py](/files/backend/app/models/password_reset_token.py.md) - Defines stored password-reset tokens associated with user accounts.
* [refresh_token.py](/files/backend/app/models/refresh_token.py.md) - Defines stored refresh tokens associated with user accounts.
* [report_run.py](/files/backend/app/models/report_run.py.md) - Defines the database model for a company research report run and its associated records.
* [report_version.py](/files/backend/app/models/report_version.py.md) - Defines the database model for a generated version of a report run.
* [sector_driver.py](/files/backend/app/models/sector_driver.py.md) - Defines the database model for a sector driver identified during a report run.
* [source_record.py](/files/backend/app/models/source_record.py.md) - Defines the database model for source material collected during a report run.
* [user.py](/files/backend/app/models/user.py.md) - Defines the database model for an application user and the user's related records.
