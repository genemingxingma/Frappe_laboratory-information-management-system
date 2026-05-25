from odoo import _, api, fields, models


CONTROL_CENTER_TEXT_TRANSLATIONS = {
    "th_TH": {
        "All Requests": "\u0e04\u0e33\u0e02\u0e2d\u0e17\u0e31\u0e49\u0e07\u0e2b\u0e21\u0e14",
        "All Samples / Accessions": "\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07 / \u0e01\u0e32\u0e23\u0e23\u0e31\u0e1a\u0e40\u0e02\u0e49\u0e32\u0e17\u0e31\u0e49\u0e07\u0e2b\u0e21\u0e14",
        "Analyst Bench": "\u0e42\u0e15\u0e4a\u0e30\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e07\u0e32\u0e19\u0e19\u0e31\u0e01\u0e27\u0e34\u0e40\u0e04\u0e23\u0e32\u0e30\u0e2b\u0e4c",
        "Analyst Focus": "\u0e08\u0e38\u0e14\u0e40\u0e19\u0e49\u0e19\u0e02\u0e2d\u0e07\u0e19\u0e31\u0e01\u0e27\u0e34\u0e40\u0e04\u0e23\u0e32\u0e30\u0e2b\u0e4c",
        "Approved changes are waiting for final effectiveness decision.": "\u0e01\u0e32\u0e23\u0e40\u0e1b\u0e25\u0e35\u0e48\u0e22\u0e19\u0e41\u0e1b\u0e25\u0e07\u0e17\u0e35\u0e48\u0e2d\u0e19\u0e38\u0e21\u0e31\u0e15\u0e34\u0e41\u0e25\u0e49\u0e27\u0e01\u0e33\u0e25\u0e31\u0e07\u0e23\u0e2d\u0e01\u0e32\u0e23\u0e15\u0e31\u0e14\u0e2a\u0e34\u0e19\u0e1b\u0e23\u0e30\u0e2a\u0e34\u0e17\u0e18\u0e34\u0e1c\u0e25\u0e02\u0e31\u0e49\u0e19\u0e2a\u0e38\u0e14\u0e17\u0e49\u0e32\u0e22",
        "Balance front desk, bench, and governance workload.": "\u0e1b\u0e23\u0e31\u0e1a\u0e2a\u0e21\u0e14\u0e38\u0e25\u0e07\u0e32\u0e19\u0e23\u0e31\u0e1a\u0e2b\u0e19\u0e49\u0e32 \u0e07\u0e32\u0e19\u0e15\u0e23\u0e27\u0e08 \u0e41\u0e25\u0e30\u0e07\u0e32\u0e19\u0e01\u0e33\u0e01\u0e31\u0e1a\u0e14\u0e39\u0e41\u0e25",
        "Before reporting, check governance and release traceability items.": "\u0e01\u0e48\u0e2d\u0e19\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19 \u0e43\u0e2b\u0e49\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e01\u0e33\u0e01\u0e31\u0e1a\u0e14\u0e39\u0e41\u0e25\u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e22\u0e49\u0e2d\u0e19\u0e01\u0e25\u0e31\u0e1a",
        "Bench & Review": "\u0e07\u0e32\u0e19\u0e15\u0e23\u0e27\u0e08\u0e41\u0e25\u0e30\u0e17\u0e1a\u0e17\u0e27\u0e19",
        "Bench & Testing": "\u0e07\u0e32\u0e19\u0e15\u0e23\u0e27\u0e08\u0e27\u0e34\u0e40\u0e04\u0e23\u0e32\u0e30\u0e2b\u0e4c",
        "Bench Manual Review": "\u0e01\u0e32\u0e23\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e14\u0e49\u0e27\u0e22\u0e04\u0e19\u0e17\u0e35\u0e48\u0e42\u0e15\u0e4a\u0e30\u0e15\u0e23\u0e27\u0e08",
        "Change Control": "\u0e01\u0e32\u0e23\u0e04\u0e27\u0e1a\u0e04\u0e38\u0e21\u0e01\u0e32\u0e23\u0e40\u0e1b\u0e25\u0e35\u0e48\u0e22\u0e19\u0e41\u0e1b\u0e25\u0e07",
        "Change ready": "\u0e01\u0e32\u0e23\u0e40\u0e1b\u0e25\u0e35\u0e48\u0e22\u0e19\u0e41\u0e1b\u0e25\u0e07\u0e1e\u0e23\u0e49\u0e2d\u0e21\u0e15\u0e23\u0e27\u0e08",
        "Changes Ready": "\u0e01\u0e32\u0e23\u0e40\u0e1b\u0e25\u0e35\u0e48\u0e22\u0e19\u0e41\u0e1b\u0e25\u0e07\u0e17\u0e35\u0e48\u0e1e\u0e23\u0e49\u0e2d\u0e21\u0e15\u0e23\u0e27\u0e08",
        "Changes Ready for Effectiveness": "\u0e01\u0e32\u0e23\u0e40\u0e1b\u0e25\u0e35\u0e48\u0e22\u0e19\u0e41\u0e1b\u0e25\u0e07\u0e17\u0e35\u0e48\u0e23\u0e2d\u0e15\u0e23\u0e27\u0e08\u0e1b\u0e23\u0e30\u0e2a\u0e34\u0e17\u0e18\u0e34\u0e1c\u0e25",
        "Check dispatch acknowledgement and release blockers.": "\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a\u0e01\u0e32\u0e23\u0e23\u0e31\u0e1a\u0e17\u0e23\u0e32\u0e1a\u0e01\u0e32\u0e23\u0e2a\u0e48\u0e07\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e41\u0e25\u0e30\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e01\u0e32\u0e23\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Check high risks, nonconformance, and change readiness.": "\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a\u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07\u0e2a\u0e39\u0e07 \u0e04\u0e27\u0e32\u0e21\u0e44\u0e21\u0e48\u0e2a\u0e2d\u0e14\u0e04\u0e25\u0e49\u0e2d\u0e07 \u0e41\u0e25\u0e30\u0e04\u0e27\u0e32\u0e21\u0e1e\u0e23\u0e49\u0e2d\u0e21\u0e02\u0e2d\u0e07\u0e01\u0e32\u0e23\u0e40\u0e1b\u0e25\u0e35\u0e48\u0e22\u0e19\u0e41\u0e1b\u0e25\u0e07",
        "Check report dispatch acknowledgement before ending the cycle.": "\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a\u0e01\u0e32\u0e23\u0e23\u0e31\u0e1a\u0e17\u0e23\u0e32\u0e1a\u0e01\u0e32\u0e23\u0e2a\u0e48\u0e07\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e01\u0e48\u0e2d\u0e19\u0e08\u0e1a\u0e23\u0e2d\u0e1a\u0e07\u0e32\u0e19",
        "Check top-priority blockers.": "\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e17\u0e35\u0e48\u0e21\u0e35\u0e25\u0e33\u0e14\u0e31\u0e1a\u0e04\u0e27\u0e32\u0e21\u0e2a\u0e33\u0e04\u0e31\u0e0d\u0e2a\u0e39\u0e07\u0e2a\u0e38\u0e14",
        "Choose Your Desk": "\u0e40\u0e25\u0e37\u0e2d\u0e01\u0e42\u0e15\u0e4a\u0e30\u0e17\u0e33\u0e07\u0e32\u0e19\u0e02\u0e2d\u0e07\u0e04\u0e38\u0e13",
        "Clear Blockers": "\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01",
        "Clear manual-review items before leaving the bench.": "\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e14\u0e49\u0e27\u0e22\u0e04\u0e19\u0e01\u0e48\u0e2d\u0e19\u0e2d\u0e2d\u0e01\u0e08\u0e32\u0e01\u0e42\u0e15\u0e4a\u0e30\u0e15\u0e23\u0e27\u0e08",
        "Clear requests to triage.": "\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e04\u0e33\u0e02\u0e2d\u0e17\u0e35\u0e48\u0e23\u0e2d\u0e04\u0e31\u0e14\u0e41\u0e22\u0e01",
        "Clear requests waiting for triage.": "\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e04\u0e33\u0e02\u0e2d\u0e17\u0e35\u0e48\u0e23\u0e2d\u0e01\u0e32\u0e23\u0e04\u0e31\u0e14\u0e41\u0e22\u0e01",
        "Clear results waiting for verification.": "\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e1c\u0e25\u0e17\u0e35\u0e48\u0e23\u0e2d\u0e01\u0e32\u0e23\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a",
        "Close overdue waste or compliance follow-up before release.": "\u0e1b\u0e34\u0e14\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e02\u0e22\u0e30\u0e2b\u0e23\u0e37\u0e2d\u0e01\u0e32\u0e23\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e14\u0e49\u0e32\u0e19\u0e04\u0e27\u0e32\u0e21\u0e2a\u0e2d\u0e14\u0e04\u0e25\u0e49\u0e2d\u0e07\u0e17\u0e35\u0e48\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14\u0e01\u0e48\u0e2d\u0e19\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Complete quote and preauthorization follow-up.": "\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e43\u0e1a\u0e40\u0e2a\u0e19\u0e2d\u0e23\u0e32\u0e04\u0e32\u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e2d\u0e19\u0e38\u0e21\u0e31\u0e15\u0e34\u0e25\u0e48\u0e27\u0e07\u0e2b\u0e19\u0e49\u0e32\u0e43\u0e2b\u0e49\u0e40\u0e2a\u0e23\u0e47\u0e08",
        "Confirm medical waste and dispatch follow-up are not overdue.": "\u0e22\u0e37\u0e19\u0e22\u0e31\u0e19\u0e27\u0e48\u0e32\u0e02\u0e22\u0e30\u0e17\u0e32\u0e07\u0e01\u0e32\u0e23\u0e41\u0e1e\u0e17\u0e22\u0e4c\u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e01\u0e32\u0e23\u0e2a\u0e48\u0e07\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e44\u0e21\u0e48\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14",
        "Control Center": "\u0e28\u0e39\u0e19\u0e22\u0e4c\u0e04\u0e27\u0e1a\u0e04\u0e38\u0e21",
        "Create or correct requests only after blockers are gone.": "\u0e2a\u0e23\u0e49\u0e32\u0e07\u0e2b\u0e23\u0e37\u0e2d\u0e41\u0e01\u0e49\u0e44\u0e02\u0e04\u0e33\u0e02\u0e2d\u0e2b\u0e25\u0e31\u0e07\u0e08\u0e32\u0e01\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e16\u0e39\u0e01\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e41\u0e25\u0e49\u0e27\u0e40\u0e17\u0e48\u0e32\u0e19\u0e31\u0e49\u0e19",
        "Daily Use": "\u0e01\u0e32\u0e23\u0e43\u0e0a\u0e49\u0e07\u0e32\u0e19\u0e1b\u0e23\u0e30\u0e08\u0e33\u0e27\u0e31\u0e19",
        "Dispatch Follow-up": "\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e01\u0e32\u0e23\u0e2a\u0e48\u0e07\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Display role is simplified to one primary desk even if your permissions inherit wider access. Use the other tabs when you need full cross-team navigation.": "\u0e1a\u0e17\u0e1a\u0e32\u0e17\u0e17\u0e35\u0e48\u0e41\u0e2a\u0e14\u0e07\u0e08\u0e30\u0e22\u0e48\u0e2d\u0e43\u0e2b\u0e49\u0e40\u0e1b\u0e47\u0e19\u0e42\u0e15\u0e4a\u0e30\u0e2b\u0e25\u0e31\u0e01\u0e2b\u0e19\u0e36\u0e48\u0e07\u0e42\u0e15\u0e4a\u0e30 \u0e41\u0e21\u0e49\u0e27\u0e48\u0e32\u0e2a\u0e34\u0e17\u0e18\u0e34\u0e4c\u0e02\u0e2d\u0e07\u0e04\u0e38\u0e13\u0e08\u0e30\u0e40\u0e02\u0e49\u0e32\u0e16\u0e36\u0e07\u0e44\u0e14\u0e49\u0e01\u0e27\u0e49\u0e32\u0e07\u0e01\u0e27\u0e48\u0e32 \u0e43\u0e0a\u0e49\u0e41\u0e17\u0e47\u0e1a\u0e2d\u0e37\u0e48\u0e19\u0e40\u0e21\u0e37\u0e48\u0e2d\u0e15\u0e49\u0e2d\u0e07\u0e19\u0e33\u0e17\u0e32\u0e07\u0e02\u0e49\u0e32\u0e21\u0e17\u0e35\u0e21",
        "Draft cleanup": "\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e09\u0e1a\u0e31\u0e1a\u0e23\u0e48\u0e32\u0e07",
        "Exception Hub": "\u0e28\u0e39\u0e19\u0e22\u0e4c\u0e02\u0e49\u0e2d\u0e22\u0e01\u0e40\u0e27\u0e49\u0e19",
        "Exceptions": "\u0e02\u0e49\u0e2d\u0e22\u0e01\u0e40\u0e27\u0e49\u0e19",
        "External & Waste": "\u0e2a\u0e48\u0e07\u0e15\u0e23\u0e27\u0e08\u0e20\u0e32\u0e22\u0e19\u0e2d\u0e01\u0e41\u0e25\u0e30\u0e02\u0e22\u0e30",
        "Finish by clearing manual review items.": "\u0e08\u0e1a\u0e07\u0e32\u0e19\u0e14\u0e49\u0e27\u0e22\u0e01\u0e32\u0e23\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e14\u0e49\u0e27\u0e22\u0e04\u0e19",
        "Focus on accession, worksheet execution, instrument runs, and any result that still needs bench-side attention.": "\u0e40\u0e19\u0e49\u0e19\u0e01\u0e32\u0e23\u0e23\u0e31\u0e1a\u0e40\u0e02\u0e49\u0e32\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07 \u0e01\u0e32\u0e23\u0e17\u0e33\u0e07\u0e32\u0e19\u0e15\u0e32\u0e21 worksheet \u0e01\u0e32\u0e23\u0e23\u0e31\u0e19\u0e40\u0e04\u0e23\u0e37\u0e48\u0e2d\u0e07\u0e21\u0e37\u0e2d \u0e41\u0e25\u0e30\u0e1c\u0e25\u0e17\u0e35\u0e48\u0e22\u0e31\u0e07\u0e15\u0e49\u0e2d\u0e07\u0e08\u0e31\u0e14\u0e01\u0e32\u0e23\u0e17\u0e35\u0e48\u0e42\u0e15\u0e4a\u0e30\u0e15\u0e23\u0e27\u0e08",
        "Focus on cross-team queue pressure, unresolved blockers, and escalations that span multiple roles.": "\u0e40\u0e19\u0e49\u0e19\u0e41\u0e23\u0e07\u0e01\u0e14\u0e14\u0e31\u0e19\u0e02\u0e2d\u0e07\u0e04\u0e34\u0e27\u0e02\u0e49\u0e32\u0e21\u0e17\u0e35\u0e21 \u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e17\u0e35\u0e48\u0e22\u0e31\u0e07\u0e44\u0e21\u0e48\u0e41\u0e01\u0e49 \u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e22\u0e01\u0e23\u0e30\u0e14\u0e31\u0e1a\u0e17\u0e35\u0e48\u0e40\u0e01\u0e35\u0e48\u0e22\u0e27\u0e02\u0e49\u0e2d\u0e07\u0e2b\u0e25\u0e32\u0e22\u0e1a\u0e17\u0e1a\u0e32\u0e17",
        "Focus on intake completeness, triage, quoting, and preauthorization before samples enter the bench.": "\u0e40\u0e19\u0e49\u0e19\u0e04\u0e27\u0e32\u0e21\u0e04\u0e23\u0e1a\u0e16\u0e49\u0e27\u0e19\u0e02\u0e2d\u0e07\u0e01\u0e32\u0e23\u0e23\u0e31\u0e1a\u0e04\u0e33\u0e02\u0e2d \u0e01\u0e32\u0e23\u0e04\u0e31\u0e14\u0e41\u0e22\u0e01 \u0e43\u0e1a\u0e40\u0e2a\u0e19\u0e2d\u0e23\u0e32\u0e04\u0e32 \u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e2d\u0e19\u0e38\u0e21\u0e31\u0e15\u0e34\u0e25\u0e48\u0e27\u0e07\u0e2b\u0e19\u0e49\u0e32\u0e01\u0e48\u0e2d\u0e19\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e40\u0e02\u0e49\u0e32\u0e2a\u0e39\u0e48\u0e42\u0e15\u0e4a\u0e30\u0e15\u0e23\u0e27\u0e08",
        "Focus on operational exceptions, QC failures, high risks, change effectiveness, and traceability follow-up.": "\u0e40\u0e19\u0e49\u0e19\u0e02\u0e49\u0e2d\u0e22\u0e01\u0e40\u0e27\u0e49\u0e19\u0e01\u0e32\u0e23\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e07\u0e32\u0e19 \u0e04\u0e27\u0e32\u0e21\u0e25\u0e49\u0e21\u0e40\u0e2b\u0e25\u0e27\u0e02\u0e2d\u0e07 QC \u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07\u0e2a\u0e39\u0e07 \u0e1b\u0e23\u0e30\u0e2a\u0e34\u0e17\u0e18\u0e34\u0e1c\u0e25\u0e02\u0e2d\u0e07\u0e01\u0e32\u0e23\u0e40\u0e1b\u0e25\u0e35\u0e48\u0e22\u0e19\u0e41\u0e1b\u0e25\u0e07 \u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e22\u0e49\u0e2d\u0e19\u0e01\u0e25\u0e31\u0e1a",
        "Focus on technical or medical verification and the release queues that can delay final reporting.": "\u0e40\u0e19\u0e49\u0e19\u0e01\u0e32\u0e23\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a\u0e17\u0e32\u0e07\u0e40\u0e17\u0e04\u0e19\u0e34\u0e04\u0e2b\u0e23\u0e37\u0e2d\u0e17\u0e32\u0e07\u0e01\u0e32\u0e23\u0e41\u0e1e\u0e17\u0e22\u0e4c \u0e41\u0e25\u0e30\u0e04\u0e34\u0e27\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e17\u0e35\u0e48\u0e2d\u0e32\u0e08\u0e17\u0e33\u0e43\u0e2b\u0e49\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e25\u0e48\u0e32\u0e0a\u0e49\u0e32",
        "Front Desk": "\u0e07\u0e32\u0e19\u0e23\u0e31\u0e1a\u0e2b\u0e19\u0e49\u0e32",
        "General Shortcuts": "\u0e17\u0e32\u0e07\u0e25\u0e31\u0e14\u0e17\u0e31\u0e48\u0e27\u0e44\u0e1b",
        "Governance": "\u0e01\u0e32\u0e23\u0e01\u0e33\u0e01\u0e31\u0e1a\u0e14\u0e39\u0e41\u0e25",
        "Guidance": "\u0e04\u0e33\u0e41\u0e19\u0e30\u0e19\u0e33",
        "Handle blockers and assigned work before opening detailed menus.": "\u0e08\u0e31\u0e14\u0e01\u0e32\u0e23\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e41\u0e25\u0e30\u0e07\u0e32\u0e19\u0e17\u0e35\u0e48\u0e44\u0e14\u0e49\u0e23\u0e31\u0e1a\u0e21\u0e2d\u0e1a\u0e2b\u0e21\u0e32\u0e22\u0e01\u0e48\u0e2d\u0e19\u0e40\u0e1b\u0e34\u0e14\u0e40\u0e21\u0e19\u0e39\u0e23\u0e32\u0e22\u0e25\u0e30\u0e40\u0e2d\u0e35\u0e22\u0e14",
        "High / Critical Risks": "\u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07\u0e2a\u0e39\u0e07 / \u0e27\u0e34\u0e01\u0e24\u0e15",
        "High Risk Hotlist": "\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07\u0e2a\u0e39\u0e07",
        "High Risks": "\u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07\u0e2a\u0e39\u0e07",
        "High risks": "\u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07\u0e2a\u0e39\u0e07",
        "High-impact risks remain open and may affect safe release.": "\u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07\u0e1c\u0e25\u0e01\u0e23\u0e30\u0e17\u0e1a\u0e2a\u0e39\u0e07\u0e22\u0e31\u0e07\u0e40\u0e1b\u0e34\u0e14\u0e2d\u0e22\u0e39\u0e48\u0e41\u0e25\u0e30\u0e2d\u0e32\u0e08\u0e01\u0e23\u0e30\u0e17\u0e1a\u0e01\u0e32\u0e23\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e1b\u0e25\u0e2d\u0e14\u0e20\u0e31\u0e22",
        "In progress": "\u0e01\u0e33\u0e25\u0e31\u0e07\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23",
        "In-Progress Samples": "\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e17\u0e35\u0e48\u0e01\u0e33\u0e25\u0e31\u0e07\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23",
        "Institution requests are blocked until preauthorization is resolved.": "\u0e04\u0e33\u0e02\u0e2d\u0e02\u0e2d\u0e07\u0e2a\u0e16\u0e32\u0e1a\u0e31\u0e19\u0e08\u0e30\u0e16\u0e39\u0e01\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e08\u0e19\u0e01\u0e27\u0e48\u0e32\u0e01\u0e32\u0e23\u0e2d\u0e19\u0e38\u0e21\u0e31\u0e15\u0e34\u0e25\u0e48\u0e27\u0e07\u0e2b\u0e19\u0e49\u0e32\u0e08\u0e30\u0e16\u0e39\u0e01\u0e41\u0e01\u0e49\u0e44\u0e02",
        "Instrument Runs": "\u0e01\u0e32\u0e23\u0e23\u0e31\u0e19\u0e40\u0e04\u0e23\u0e37\u0e48\u0e2d\u0e07\u0e21\u0e37\u0e2d",
        "Intake": "\u0e01\u0e32\u0e23\u0e23\u0e31\u0e1a\u0e40\u0e02\u0e49\u0e32",
        "Lab Control Center": "\u0e28\u0e39\u0e19\u0e22\u0e4c\u0e04\u0e27\u0e1a\u0e04\u0e38\u0e21\u0e2b\u0e49\u0e2d\u0e07\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e01\u0e32\u0e23",
        "Lab Manager Desk": "\u0e42\u0e15\u0e4a\u0e30\u0e1c\u0e39\u0e49\u0e08\u0e31\u0e14\u0e01\u0e32\u0e23\u0e2b\u0e49\u0e2d\u0e07\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e01\u0e32\u0e23",
        "Manager Desk": "\u0e42\u0e15\u0e4a\u0e30\u0e1c\u0e39\u0e49\u0e08\u0e31\u0e14\u0e01\u0e32\u0e23",
        "Manager Snapshot": "\u0e20\u0e32\u0e1e\u0e23\u0e27\u0e21\u0e1c\u0e39\u0e49\u0e08\u0e31\u0e14\u0e01\u0e32\u0e23",
        "Manual Review Queue": "\u0e04\u0e34\u0e27\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e14\u0e49\u0e27\u0e22\u0e04\u0e19",
        "Manual review on bench": "\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e14\u0e49\u0e27\u0e22\u0e04\u0e19\u0e17\u0e35\u0e48\u0e42\u0e15\u0e4a\u0e30\u0e15\u0e23\u0e27\u0e08",
        "Medical Testing, from Request to Report": "\u0e01\u0e32\u0e23\u0e15\u0e23\u0e27\u0e08\u0e17\u0e32\u0e07\u0e01\u0e32\u0e23\u0e41\u0e1e\u0e17\u0e22\u0e4c\u0e08\u0e32\u0e01\u0e04\u0e33\u0e02\u0e2d\u0e16\u0e36\u0e07\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Medical Waste": "\u0e02\u0e22\u0e30\u0e17\u0e32\u0e07\u0e01\u0e32\u0e23\u0e41\u0e1e\u0e17\u0e22\u0e4c",
        "Medical waste is still pending disposal past target time.": "\u0e02\u0e22\u0e30\u0e17\u0e32\u0e07\u0e01\u0e32\u0e23\u0e41\u0e1e\u0e17\u0e22\u0e4c\u0e22\u0e31\u0e07\u0e23\u0e2d\u0e01\u0e33\u0e08\u0e31\u0e14\u0e40\u0e01\u0e34\u0e19\u0e40\u0e27\u0e25\u0e32\u0e17\u0e35\u0e48\u0e01\u0e33\u0e2b\u0e19\u0e14",
        "Move into worksheets and instrument runs.": "\u0e40\u0e02\u0e49\u0e32\u0e2a\u0e39\u0e48 worksheet \u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e23\u0e31\u0e19\u0e40\u0e04\u0e23\u0e37\u0e48\u0e2d\u0e07\u0e21\u0e37\u0e2d",
        "Move through worksheets and active runs.": "\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e07\u0e32\u0e19\u0e1c\u0e48\u0e32\u0e19 worksheet \u0e41\u0e25\u0e30\u0e23\u0e2d\u0e1a\u0e23\u0e31\u0e19\u0e17\u0e35\u0e48\u0e43\u0e0a\u0e49\u0e07\u0e32\u0e19\u0e2d\u0e22\u0e39\u0e48",
        "My Activities": "\u0e01\u0e34\u0e08\u0e01\u0e23\u0e23\u0e21\u0e02\u0e2d\u0e07\u0e09\u0e31\u0e19",
        "My Assigned Activities": "\u0e01\u0e34\u0e08\u0e01\u0e23\u0e23\u0e21\u0e17\u0e35\u0e48\u0e21\u0e2d\u0e1a\u0e2b\u0e21\u0e32\u0e22\u0e43\u0e2b\u0e49\u0e09\u0e31\u0e19",
        "My Desk": "\u0e42\u0e15\u0e4a\u0e30\u0e02\u0e2d\u0e07\u0e09\u0e31\u0e19",
        "My Lab Activities": "\u0e01\u0e34\u0e08\u0e01\u0e23\u0e23\u0e21\u0e2b\u0e49\u0e2d\u0e07\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e01\u0e32\u0e23\u0e02\u0e2d\u0e07\u0e09\u0e31\u0e19",
        "My Overdue Activities": "\u0e01\u0e34\u0e08\u0e01\u0e23\u0e23\u0e21\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14\u0e02\u0e2d\u0e07\u0e09\u0e31\u0e19",
        "My Overdue Lab Activities": "\u0e01\u0e34\u0e08\u0e01\u0e23\u0e23\u0e21\u0e2b\u0e49\u0e2d\u0e07\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e01\u0e32\u0e23\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14\u0e02\u0e2d\u0e07\u0e09\u0e31\u0e19",
        "New Request": "\u0e04\u0e33\u0e02\u0e2d\u0e43\u0e2b\u0e21\u0e48",
        "New Test Request": "\u0e04\u0e33\u0e02\u0e2d\u0e15\u0e23\u0e27\u0e08\u0e43\u0e2b\u0e21\u0e48",
        "New requests still need completeness check and routing.": "\u0e04\u0e33\u0e02\u0e2d\u0e43\u0e2b\u0e21\u0e48\u0e22\u0e31\u0e07\u0e15\u0e49\u0e2d\u0e07\u0e15\u0e23\u0e27\u0e08\u0e04\u0e27\u0e32\u0e21\u0e04\u0e23\u0e1a\u0e16\u0e49\u0e27\u0e19\u0e41\u0e25\u0e30\u0e01\u0e33\u0e2b\u0e19\u0e14\u0e40\u0e2a\u0e49\u0e19\u0e17\u0e32\u0e07",
        "Next steps:": "\u0e02\u0e31\u0e49\u0e19\u0e15\u0e2d\u0e19\u0e16\u0e31\u0e14\u0e44\u0e1b:",
        "No critical blockers right now": "\u0e02\u0e13\u0e30\u0e19\u0e35\u0e49\u0e44\u0e21\u0e48\u0e21\u0e35\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e2a\u0e33\u0e04\u0e31\u0e0d",
        "Nonconformance / CAPA": "\u0e04\u0e27\u0e32\u0e21\u0e44\u0e21\u0e48\u0e2a\u0e2d\u0e14\u0e04\u0e25\u0e49\u0e2d\u0e07 / CAPA",
        "Only then move to new request creation or draft cleanup.": "\u0e08\u0e32\u0e01\u0e19\u0e31\u0e49\u0e19\u0e08\u0e36\u0e07\u0e2a\u0e23\u0e49\u0e32\u0e07\u0e04\u0e33\u0e02\u0e2d\u0e43\u0e2b\u0e21\u0e48\u0e2b\u0e23\u0e37\u0e2d\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e09\u0e1a\u0e31\u0e1a\u0e23\u0e48\u0e32\u0e07",
        "Open Exceptions": "\u0e02\u0e49\u0e2d\u0e22\u0e01\u0e40\u0e27\u0e49\u0e19\u0e17\u0e35\u0e48\u0e40\u0e1b\u0e34\u0e14\u0e2d\u0e22\u0e39\u0e48",
        "Open tasks": "\u0e07\u0e32\u0e19\u0e17\u0e35\u0e48\u0e40\u0e1b\u0e34\u0e14\u0e2d\u0e22\u0e39\u0e48",
        "Open the highest-priority queue in the top section.": "\u0e40\u0e1b\u0e34\u0e14\u0e04\u0e34\u0e27\u0e17\u0e35\u0e48\u0e21\u0e35\u0e25\u0e33\u0e14\u0e31\u0e1a\u0e04\u0e27\u0e32\u0e21\u0e2a\u0e33\u0e04\u0e31\u0e0d\u0e2a\u0e39\u0e07\u0e2a\u0e38\u0e14\u0e43\u0e19\u0e2a\u0e48\u0e27\u0e19\u0e1a\u0e19",
        "Operational Snapshot": "\u0e20\u0e32\u0e1e\u0e23\u0e27\u0e21\u0e01\u0e32\u0e23\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e07\u0e32\u0e19",
        "Operational exceptions are waiting for assignment or closure.": "\u0e02\u0e49\u0e2d\u0e22\u0e01\u0e40\u0e27\u0e49\u0e19\u0e01\u0e32\u0e23\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e07\u0e32\u0e19\u0e01\u0e33\u0e25\u0e31\u0e07\u0e23\u0e2d\u0e01\u0e32\u0e23\u0e21\u0e2d\u0e1a\u0e2b\u0e21\u0e32\u0e22\u0e2b\u0e23\u0e37\u0e2d\u0e1b\u0e34\u0e14\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23",
        "Overdue Samples": "\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14",
        "Overdue Waste": "\u0e02\u0e22\u0e30\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14",
        "Overdue Waste Batches": "\u0e0a\u0e38\u0e14\u0e02\u0e22\u0e30\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14",
        "Overdue samples": "\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14",
        "Pending Preauthorizations": "\u0e01\u0e32\u0e23\u0e2d\u0e19\u0e38\u0e21\u0e31\u0e15\u0e34\u0e25\u0e48\u0e27\u0e07\u0e2b\u0e19\u0e49\u0e32\u0e17\u0e35\u0e48\u0e23\u0e2d\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23",
        "Preauthorization pending": "\u0e23\u0e2d\u0e01\u0e32\u0e23\u0e2d\u0e19\u0e38\u0e21\u0e31\u0e15\u0e34\u0e25\u0e48\u0e27\u0e07\u0e2b\u0e19\u0e49\u0e32",
        "Preauthorizations": "\u0e01\u0e32\u0e23\u0e2d\u0e19\u0e38\u0e21\u0e31\u0e15\u0e34\u0e25\u0e48\u0e27\u0e07\u0e2b\u0e19\u0e49\u0e32",
        "Primary Actions": "\u0e01\u0e32\u0e23\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23\u0e2b\u0e25\u0e31\u0e01",
        "QC / exception / NCR": "QC / \u0e02\u0e49\u0e2d\u0e22\u0e01\u0e40\u0e27\u0e49\u0e19 / NCR",
        "QC Runs": "\u0e01\u0e32\u0e23\u0e23\u0e31\u0e19 QC",
        "QC failures in the last 7 days may block release decisions.": "\u0e04\u0e27\u0e32\u0e21\u0e25\u0e49\u0e21\u0e40\u0e2b\u0e25\u0e27\u0e02\u0e2d\u0e07 QC \u0e43\u0e19 7 \u0e27\u0e31\u0e19\u0e17\u0e35\u0e48\u0e1c\u0e48\u0e32\u0e19\u0e21\u0e32\u0e2d\u0e32\u0e08\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e01\u0e32\u0e23\u0e15\u0e31\u0e14\u0e2a\u0e34\u0e19\u0e43\u0e08\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "QC rejects": "QC \u0e44\u0e21\u0e48\u0e1c\u0e48\u0e32\u0e19",
        "Quality": "\u0e04\u0e38\u0e13\u0e20\u0e32\u0e1e",
        "Quality Desk": "\u0e42\u0e15\u0e4a\u0e30\u0e04\u0e38\u0e13\u0e20\u0e32\u0e1e",
        "Quality Focus": "\u0e08\u0e38\u0e14\u0e40\u0e19\u0e49\u0e19\u0e14\u0e49\u0e32\u0e19\u0e04\u0e38\u0e13\u0e20\u0e32\u0e1e",
        "Quality Gates": "\u0e14\u0e48\u0e32\u0e19\u0e04\u0e38\u0e13\u0e20\u0e32\u0e1e",
        "Quote waiting": "\u0e23\u0e2d\u0e43\u0e1a\u0e40\u0e2a\u0e19\u0e2d\u0e23\u0e32\u0e04\u0e32",
        "Receive Sample": "\u0e23\u0e31\u0e1a\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07",
        "Received": "\u0e23\u0e31\u0e1a\u0e41\u0e25\u0e49\u0e27",
        "Received Samples": "\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e17\u0e35\u0e48\u0e23\u0e31\u0e1a\u0e41\u0e25\u0e49\u0e27",
        "Recent QC Rejects": "QC \u0e44\u0e21\u0e48\u0e1c\u0e48\u0e32\u0e19\u0e25\u0e48\u0e32\u0e2a\u0e38\u0e14",
        "Reception Desk": "\u0e42\u0e15\u0e4a\u0e30\u0e23\u0e31\u0e1a\u0e2b\u0e19\u0e49\u0e32",
        "Reception Focus": "\u0e08\u0e38\u0e14\u0e40\u0e19\u0e49\u0e19\u0e07\u0e32\u0e19\u0e23\u0e31\u0e1a\u0e2b\u0e19\u0e49\u0e32",
        "Referral Lifecycle": "\u0e27\u0e07\u0e08\u0e23\u0e2a\u0e48\u0e07\u0e15\u0e23\u0e27\u0e08\u0e20\u0e32\u0e22\u0e19\u0e2d\u0e01",
        "Release Blockers": "\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e01\u0e32\u0e23\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Release Blockers and Compliance": "\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e01\u0e32\u0e23\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e41\u0e25\u0e30\u0e04\u0e27\u0e32\u0e21\u0e2a\u0e2d\u0e14\u0e04\u0e25\u0e49\u0e2d\u0e07",
        "Release Gate Blockers": "\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e14\u0e48\u0e32\u0e19\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Release Gates": "\u0e14\u0e48\u0e32\u0e19\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Release Safely": "\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e1b\u0e25\u0e2d\u0e14\u0e20\u0e31\u0e22",
        "Release gates": "\u0e14\u0e48\u0e32\u0e19\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Released reports were sent but still lack acknowledgement follow-up.": "\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e17\u0e35\u0e48\u0e2d\u0e2d\u0e01\u0e41\u0e25\u0e49\u0e27\u0e16\u0e39\u0e01\u0e2a\u0e48\u0e07\u0e44\u0e1b\u0e41\u0e25\u0e49\u0e27\u0e41\u0e15\u0e48\u0e22\u0e31\u0e07\u0e02\u0e32\u0e14\u0e01\u0e32\u0e23\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e01\u0e32\u0e23\u0e23\u0e31\u0e1a\u0e17\u0e23\u0e32\u0e1a",
        "Reports Not Acknowledged": "\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e17\u0e35\u0e48\u0e22\u0e31\u0e07\u0e44\u0e21\u0e48\u0e23\u0e31\u0e1a\u0e17\u0e23\u0e32\u0e1a",
        "Reports not acknowledged": "\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e17\u0e35\u0e48\u0e22\u0e31\u0e07\u0e44\u0e21\u0e48\u0e23\u0e31\u0e1a\u0e17\u0e23\u0e32\u0e1a",
        "Request to Report": "\u0e08\u0e32\u0e01\u0e04\u0e33\u0e02\u0e2d\u0e16\u0e36\u0e07\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Requests": "\u0e04\u0e33\u0e02\u0e2d",
        "Requests to Quote": "\u0e04\u0e33\u0e02\u0e2d\u0e23\u0e2d\u0e43\u0e1a\u0e40\u0e2a\u0e19\u0e2d\u0e23\u0e32\u0e04\u0e32",
        "Requests to Triage": "\u0e04\u0e33\u0e02\u0e2d\u0e23\u0e2d\u0e04\u0e31\u0e14\u0e41\u0e22\u0e01",
        "Resolve high risks and change-control blockers.": "\u0e41\u0e01\u0e49\u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07\u0e2a\u0e39\u0e07\u0e41\u0e25\u0e30\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e01\u0e32\u0e23\u0e04\u0e27\u0e1a\u0e04\u0e38\u0e21\u0e01\u0e32\u0e23\u0e40\u0e1b\u0e25\u0e35\u0e48\u0e22\u0e19\u0e41\u0e1b\u0e25\u0e07",
        "Resolve quote and payer approval items.": "\u0e41\u0e01\u0e49\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e43\u0e1a\u0e40\u0e2a\u0e19\u0e2d\u0e23\u0e32\u0e04\u0e32\u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e2d\u0e19\u0e38\u0e21\u0e31\u0e15\u0e34\u0e02\u0e2d\u0e07\u0e1c\u0e39\u0e49\u0e0a\u0e33\u0e23\u0e30\u0e40\u0e07\u0e34\u0e19",
        "Results to Verify": "\u0e1c\u0e25\u0e23\u0e2d\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a",
        "Return to governance before report release.": "\u0e01\u0e25\u0e31\u0e1a\u0e21\u0e32\u0e15\u0e23\u0e27\u0e08\u0e07\u0e32\u0e19\u0e01\u0e33\u0e01\u0e31\u0e1a\u0e14\u0e39\u0e41\u0e25\u0e01\u0e48\u0e2d\u0e19\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Return to governance items before report release.": "\u0e01\u0e25\u0e31\u0e1a\u0e21\u0e32\u0e15\u0e23\u0e27\u0e08\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e01\u0e33\u0e01\u0e31\u0e1a\u0e14\u0e39\u0e41\u0e25\u0e01\u0e48\u0e2d\u0e19\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Review": "\u0e17\u0e1a\u0e17\u0e27\u0e19",
        "Review & Release": "\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e41\u0e25\u0e30\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Review QC reject and exception queues first.": "\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e04\u0e34\u0e27 QC \u0e44\u0e21\u0e48\u0e1c\u0e48\u0e32\u0e19\u0e41\u0e25\u0e30\u0e04\u0e34\u0e27\u0e02\u0e49\u0e2d\u0e22\u0e01\u0e40\u0e27\u0e49\u0e19\u0e01\u0e48\u0e2d\u0e19",
        "Review manual-review and overdue samples.": "\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e14\u0e49\u0e27\u0e22\u0e04\u0e19\u0e41\u0e25\u0e30\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14",
        "Review manual-review backlog and overdue samples.": "\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e07\u0e32\u0e19\u0e04\u0e49\u0e32\u0e07\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e14\u0e49\u0e27\u0e22\u0e04\u0e19\u0e41\u0e25\u0e30\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14",
        "Review open exceptions and QC rejects first.": "\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e02\u0e49\u0e2d\u0e22\u0e01\u0e40\u0e27\u0e49\u0e19\u0e17\u0e35\u0e48\u0e40\u0e1b\u0e34\u0e14\u0e2d\u0e22\u0e39\u0e48\u0e41\u0e25\u0e30 QC \u0e44\u0e21\u0e48\u0e1c\u0e48\u0e32\u0e19\u0e01\u0e48\u0e2d\u0e19",
        "Reviewer Desk": "\u0e42\u0e15\u0e4a\u0e30\u0e1c\u0e39\u0e49\u0e17\u0e1a\u0e17\u0e27\u0e19",
        "Reviewer Focus": "\u0e08\u0e38\u0e14\u0e40\u0e19\u0e49\u0e19\u0e02\u0e2d\u0e07\u0e1c\u0e39\u0e49\u0e17\u0e1a\u0e17\u0e27\u0e19",
        "Risk Register": "\u0e17\u0e30\u0e40\u0e1a\u0e35\u0e22\u0e19\u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07",
        "Role Actions": "\u0e01\u0e32\u0e23\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23\u0e15\u0e32\u0e21\u0e1a\u0e17\u0e1a\u0e32\u0e17",
        "Runs open": "\u0e23\u0e2d\u0e1a\u0e23\u0e31\u0e19\u0e17\u0e35\u0e48\u0e40\u0e1b\u0e34\u0e14\u0e2d\u0e22\u0e39\u0e48",
        "Samples": "\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07",
        "Samples are late against target TAT and should be reviewed first.": "\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e40\u0e01\u0e34\u0e19 TAT \u0e40\u0e1b\u0e49\u0e32\u0e2b\u0e21\u0e32\u0e22\u0e41\u0e25\u0e30\u0e04\u0e27\u0e23\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e01\u0e48\u0e2d\u0e19",
        "Samples are received but not fully accessioned into bench work.": "\u0e23\u0e31\u0e1a\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e41\u0e25\u0e49\u0e27\u0e41\u0e15\u0e48\u0e22\u0e31\u0e07\u0e44\u0e21\u0e48\u0e44\u0e14\u0e49\u0e40\u0e02\u0e49\u0e32\u0e2a\u0e39\u0e48\u0e07\u0e32\u0e19\u0e15\u0e23\u0e27\u0e08\u0e04\u0e23\u0e1a\u0e16\u0e49\u0e27\u0e19",
        "Samples have open blocking release-gate items that must be resolved before reporting.": "\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e21\u0e35\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e14\u0e48\u0e32\u0e19\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e17\u0e35\u0e48\u0e22\u0e31\u0e07\u0e40\u0e1b\u0e34\u0e14\u0e2d\u0e22\u0e39\u0e48\u0e41\u0e25\u0e30\u0e15\u0e49\u0e2d\u0e07\u0e41\u0e01\u0e49\u0e01\u0e48\u0e2d\u0e19\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Snapshot": "\u0e20\u0e32\u0e1e\u0e23\u0e27\u0e21",
        "Start from overdue or blocked items.": "\u0e40\u0e23\u0e34\u0e48\u0e21\u0e08\u0e32\u0e01\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14\u0e2b\u0e23\u0e37\u0e2d\u0e16\u0e39\u0e01\u0e1a\u0e25\u0e47\u0e2d\u0e01",
        "Start from overdue, risk, QC, and verification blockers.": "\u0e40\u0e23\u0e34\u0e48\u0e21\u0e08\u0e32\u0e01\u0e15\u0e31\u0e27\u0e1a\u0e25\u0e47\u0e2d\u0e01\u0e14\u0e49\u0e32\u0e19\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14 \u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07 QC \u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a",
        "Start from received and in-progress samples.": "\u0e40\u0e23\u0e34\u0e48\u0e21\u0e08\u0e32\u0e01\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e17\u0e35\u0e48\u0e23\u0e31\u0e1a\u0e41\u0e25\u0e49\u0e27\u0e41\u0e25\u0e30\u0e01\u0e33\u0e25\u0e31\u0e07\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23",
        "Start from received or in-progress samples.": "\u0e40\u0e23\u0e34\u0e48\u0e21\u0e08\u0e32\u0e01\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e17\u0e35\u0e48\u0e23\u0e31\u0e1a\u0e41\u0e25\u0e49\u0e27\u0e2b\u0e23\u0e37\u0e2d\u0e01\u0e33\u0e25\u0e31\u0e07\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23",
        "Step 1": "\u0e02\u0e31\u0e49\u0e19\u0e15\u0e2d\u0e19\u0e17\u0e35\u0e48 1",
        "Step 2": "\u0e02\u0e31\u0e49\u0e19\u0e15\u0e2d\u0e19\u0e17\u0e35\u0e48 2",
        "Step 3": "\u0e02\u0e31\u0e49\u0e19\u0e15\u0e2d\u0e19\u0e17\u0e35\u0e48 3",
        "Tasks already assigned to you are overdue and should be cleared before general queue work.": "\u0e07\u0e32\u0e19\u0e17\u0e35\u0e48\u0e21\u0e2d\u0e1a\u0e2b\u0e21\u0e32\u0e22\u0e43\u0e2b\u0e49\u0e04\u0e38\u0e13\u0e40\u0e01\u0e34\u0e19\u0e01\u0e33\u0e2b\u0e19\u0e14\u0e41\u0e25\u0e49\u0e27 \u0e04\u0e27\u0e23\u0e40\u0e04\u0e25\u0e35\u0e22\u0e23\u0e4c\u0e01\u0e48\u0e2d\u0e19\u0e17\u0e33\u0e07\u0e32\u0e19\u0e04\u0e34\u0e27\u0e17\u0e31\u0e48\u0e27\u0e44\u0e1b",
        "Technical or medical verification is waiting before release.": "\u0e01\u0e33\u0e25\u0e31\u0e07\u0e23\u0e2d\u0e01\u0e32\u0e23\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a\u0e17\u0e32\u0e07\u0e40\u0e17\u0e04\u0e19\u0e34\u0e04\u0e2b\u0e23\u0e37\u0e2d\u0e17\u0e32\u0e07\u0e01\u0e32\u0e23\u0e41\u0e1e\u0e17\u0e22\u0e4c\u0e01\u0e48\u0e2d\u0e19\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "These results require analyst or reviewer attention before completion.": "\u0e1c\u0e25\u0e40\u0e2b\u0e25\u0e48\u0e32\u0e19\u0e35\u0e49\u0e15\u0e49\u0e2d\u0e07\u0e43\u0e2b\u0e49\u0e19\u0e31\u0e01\u0e27\u0e34\u0e40\u0e04\u0e23\u0e32\u0e30\u0e2b\u0e4c\u0e2b\u0e23\u0e37\u0e2d\u0e1c\u0e39\u0e49\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23\u0e01\u0e48\u0e2d\u0e19\u0e40\u0e2a\u0e23\u0e47\u0e08\u0e2a\u0e34\u0e49\u0e19",
        "This page is the daily cockpit. Use it to decide what must be handled now, then jump directly to the correct queue without hunting through menus.": "\u0e2b\u0e19\u0e49\u0e32\u0e19\u0e35\u0e49\u0e04\u0e37\u0e2d\u0e28\u0e39\u0e19\u0e22\u0e4c\u0e04\u0e27\u0e1a\u0e04\u0e38\u0e21\u0e1b\u0e23\u0e30\u0e08\u0e33\u0e27\u0e31\u0e19 \u0e43\u0e0a\u0e49\u0e15\u0e31\u0e14\u0e2a\u0e34\u0e19\u0e27\u0e48\u0e32\u0e07\u0e32\u0e19\u0e43\u0e14\u0e15\u0e49\u0e2d\u0e07\u0e08\u0e31\u0e14\u0e01\u0e32\u0e23\u0e17\u0e31\u0e19\u0e17\u0e35 \u0e41\u0e25\u0e49\u0e27\u0e44\u0e1b\u0e22\u0e31\u0e07\u0e04\u0e34\u0e27\u0e17\u0e35\u0e48\u0e16\u0e39\u0e01\u0e15\u0e49\u0e2d\u0e07\u0e42\u0e14\u0e22\u0e44\u0e21\u0e48\u0e15\u0e49\u0e2d\u0e07\u0e04\u0e49\u0e19\u0e2b\u0e32\u0e40\u0e21\u0e19\u0e39",
        "To verify": "\u0e23\u0e2d\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a",
        "Today First": "\u0e07\u0e32\u0e19\u0e2a\u0e33\u0e04\u0e31\u0e0d\u0e27\u0e31\u0e19\u0e19\u0e35\u0e49",
        "Triage waiting": "\u0e23\u0e2d\u0e04\u0e31\u0e14\u0e41\u0e22\u0e01",
        "Use My Work for your role or Workflow Queues for cross-team work.": "\u0e43\u0e0a\u0e49 \u201c\u0e07\u0e32\u0e19\u0e02\u0e2d\u0e07\u0e09\u0e31\u0e19\u201d \u0e15\u0e32\u0e21\u0e1a\u0e17\u0e1a\u0e32\u0e17\u0e02\u0e2d\u0e07\u0e04\u0e38\u0e13 \u0e2b\u0e23\u0e37\u0e2d\u0e43\u0e0a\u0e49\u0e04\u0e34\u0e27\u0e40\u0e27\u0e34\u0e23\u0e4c\u0e01\u0e42\u0e1f\u0e25\u0e27\u0e4c\u0e2a\u0e33\u0e2b\u0e23\u0e31\u0e1a\u0e07\u0e32\u0e19\u0e02\u0e49\u0e32\u0e21\u0e17\u0e35\u0e21",
        "Use the Operations and Governance tabs below to continue routine work and preventive follow-up.": "\u0e43\u0e0a\u0e49\u0e41\u0e17\u0e47\u0e1a\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e01\u0e32\u0e23\u0e41\u0e25\u0e30\u0e01\u0e33\u0e01\u0e31\u0e1a\u0e14\u0e39\u0e41\u0e25\u0e14\u0e49\u0e32\u0e19\u0e25\u0e48\u0e32\u0e07\u0e40\u0e1e\u0e37\u0e48\u0e2d\u0e17\u0e33\u0e07\u0e32\u0e19\u0e1b\u0e23\u0e30\u0e08\u0e33\u0e41\u0e25\u0e30\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e40\u0e0a\u0e34\u0e07\u0e1b\u0e49\u0e2d\u0e07\u0e01\u0e31\u0e19\u0e15\u0e48\u0e2d",
        "Use the snapshot tab to review throughput and bottlenecks.": "\u0e43\u0e0a\u0e49\u0e41\u0e17\u0e47\u0e1a\u0e20\u0e32\u0e1e\u0e23\u0e27\u0e21\u0e40\u0e1e\u0e37\u0e48\u0e2d\u0e15\u0e23\u0e27\u0e08\u0e1b\u0e23\u0e34\u0e21\u0e32\u0e13\u0e07\u0e32\u0e19\u0e41\u0e25\u0e30\u0e04\u0e2d\u0e02\u0e27\u0e14",
        "Use this page as your daily entry point and follow the priority list before switching into detailed menus.": "\u0e43\u0e0a\u0e49\u0e2b\u0e19\u0e49\u0e32\u0e19\u0e35\u0e49\u0e40\u0e1b\u0e47\u0e19\u0e08\u0e38\u0e14\u0e40\u0e23\u0e34\u0e48\u0e21\u0e15\u0e49\u0e19\u0e1b\u0e23\u0e30\u0e08\u0e33\u0e27\u0e31\u0e19 \u0e41\u0e25\u0e30\u0e17\u0e33\u0e15\u0e32\u0e21\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e25\u0e33\u0e14\u0e31\u0e1a\u0e04\u0e27\u0e32\u0e21\u0e2a\u0e33\u0e04\u0e31\u0e0d\u0e01\u0e48\u0e2d\u0e19\u0e40\u0e02\u0e49\u0e32\u0e40\u0e21\u0e19\u0e39\u0e25\u0e30\u0e40\u0e2d\u0e35\u0e22\u0e14",
        "Use when a request is still at intake stage.": "\u0e43\u0e0a\u0e49\u0e40\u0e21\u0e37\u0e48\u0e2d\u0e04\u0e33\u0e02\u0e2d\u0e22\u0e31\u0e07\u0e2d\u0e22\u0e39\u0e48\u0e43\u0e19\u0e02\u0e31\u0e49\u0e19\u0e23\u0e31\u0e1a\u0e40\u0e02\u0e49\u0e32",
        "Use when quality, risk, or compliance can delay safe release.": "\u0e43\u0e0a\u0e49\u0e40\u0e21\u0e37\u0e48\u0e2d\u0e04\u0e38\u0e13\u0e20\u0e32\u0e1e \u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07 \u0e2b\u0e23\u0e37\u0e2d\u0e04\u0e27\u0e32\u0e21\u0e2a\u0e2d\u0e14\u0e04\u0e25\u0e49\u0e2d\u0e07\u0e2d\u0e32\u0e08\u0e17\u0e33\u0e43\u0e2b\u0e49\u0e01\u0e32\u0e23\u0e2d\u0e2d\u0e01\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19\u0e1b\u0e25\u0e2d\u0e14\u0e20\u0e31\u0e22\u0e25\u0e48\u0e32\u0e0a\u0e49\u0e32",
        "Use when results are waiting for reviewer action or dispatch follow-up.": "\u0e43\u0e0a\u0e49\u0e40\u0e21\u0e37\u0e48\u0e2d\u0e1c\u0e25\u0e23\u0e2d\u0e01\u0e32\u0e23\u0e14\u0e33\u0e40\u0e19\u0e34\u0e19\u0e01\u0e32\u0e23\u0e08\u0e32\u0e01\u0e1c\u0e39\u0e49\u0e17\u0e1a\u0e17\u0e27\u0e19\u0e2b\u0e23\u0e37\u0e2d\u0e01\u0e32\u0e23\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e01\u0e32\u0e23\u0e2a\u0e48\u0e07\u0e23\u0e32\u0e22\u0e07\u0e32\u0e19",
        "Use when samples have entered accession, worksheet, or run execution.": "\u0e43\u0e0a\u0e49\u0e40\u0e21\u0e37\u0e48\u0e2d\u0e15\u0e31\u0e27\u0e2d\u0e22\u0e48\u0e32\u0e07\u0e40\u0e02\u0e49\u0e32\u0e2a\u0e39\u0e48\u0e01\u0e32\u0e23\u0e23\u0e31\u0e1a\u0e40\u0e02\u0e49\u0e32 worksheet \u0e2b\u0e23\u0e37\u0e2d\u0e01\u0e32\u0e23\u0e23\u0e31\u0e19\u0e07\u0e32\u0e19\u0e41\u0e25\u0e49\u0e27",
        "Verify Results": "\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a\u0e1c\u0e25",
        "Work inside the tab closest to your role.": "\u0e17\u0e33\u0e07\u0e32\u0e19\u0e43\u0e19\u0e41\u0e17\u0e47\u0e1a\u0e17\u0e35\u0e48\u0e43\u0e01\u0e25\u0e49\u0e01\u0e31\u0e1a\u0e1a\u0e17\u0e1a\u0e32\u0e17\u0e02\u0e2d\u0e07\u0e04\u0e38\u0e13\u0e21\u0e32\u0e01\u0e17\u0e35\u0e48\u0e2a\u0e38\u0e14",
        "Work inside the tab that matches your role.": "\u0e17\u0e33\u0e07\u0e32\u0e19\u0e43\u0e19\u0e41\u0e17\u0e47\u0e1a\u0e17\u0e35\u0e48\u0e15\u0e23\u0e07\u0e01\u0e31\u0e1a\u0e1a\u0e17\u0e1a\u0e32\u0e17\u0e02\u0e2d\u0e07\u0e04\u0e38\u0e13",
        "Workflow Entry Points": "\u0e08\u0e38\u0e14\u0e40\u0e02\u0e49\u0e32\u0e40\u0e27\u0e34\u0e23\u0e4c\u0e01\u0e42\u0e1f\u0e25\u0e27\u0e4c",
        "Worksheets": "Worksheet",
        "You already have laboratory follow-up items assigned in the activity queue.": "\u0e21\u0e35\u0e23\u0e32\u0e22\u0e01\u0e32\u0e23\u0e15\u0e34\u0e14\u0e15\u0e32\u0e21\u0e02\u0e2d\u0e07\u0e2b\u0e49\u0e2d\u0e07\u0e1b\u0e0f\u0e34\u0e1a\u0e31\u0e15\u0e34\u0e01\u0e32\u0e23\u0e17\u0e35\u0e48\u0e21\u0e2d\u0e1a\u0e2b\u0e21\u0e32\u0e22\u0e43\u0e2b\u0e49\u0e04\u0e38\u0e13\u0e2d\u0e22\u0e39\u0e48\u0e41\u0e25\u0e49\u0e27\u0e43\u0e19\u0e04\u0e34\u0e27\u0e01\u0e34\u0e08\u0e01\u0e23\u0e23\u0e21",
        "draft / triage / quote": "\u0e09\u0e1a\u0e31\u0e1a\u0e23\u0e48\u0e32\u0e07 / \u0e04\u0e31\u0e14\u0e41\u0e22\u0e01 / \u0e43\u0e1a\u0e40\u0e2a\u0e19\u0e2d\u0e23\u0e32\u0e04\u0e32",
        "risk / change / waste": "\u0e04\u0e27\u0e32\u0e21\u0e40\u0e2a\u0e35\u0e48\u0e22\u0e07 / \u0e01\u0e32\u0e23\u0e40\u0e1b\u0e25\u0e35\u0e48\u0e22\u0e19\u0e41\u0e1b\u0e25\u0e07 / \u0e02\u0e22\u0e30",
        "verify / manual review": "\u0e15\u0e23\u0e27\u0e08\u0e2a\u0e2d\u0e1a / \u0e17\u0e1a\u0e17\u0e27\u0e19\u0e14\u0e49\u0e27\u0e22\u0e04\u0e19"
    },
    "zh_CN": {
        "All Requests": "\u5168\u90e8\u7533\u8bf7",
        "All Samples / Accessions": "\u5168\u90e8\u6807\u672c / \u63a5\u6536",
        "Analyst Bench": "\u68c0\u6d4b\u5de5\u4f5c\u53f0",
        "Analyst Focus": "\u68c0\u6d4b\u4eba\u5458\u91cd\u70b9",
        "Approved changes are waiting for final effectiveness decision.": "\u5df2\u6279\u51c6\u7684\u53d8\u66f4\u6b63\u5728\u7b49\u5f85\u6700\u7ec8\u6709\u6548\u6027\u5224\u5b9a\u3002",
        "Balance front desk, bench, and governance workload.": "\u5e73\u8861\u524d\u53f0\u3001\u68c0\u6d4b\u5de5\u4f5c\u53f0\u548c\u6cbb\u7406\u4e8b\u9879\u7684\u5de5\u4f5c\u91cf\u3002",
        "Before reporting, check governance and release traceability items.": "\u62a5\u544a\u53d1\u5e03\u524d\uff0c\u68c0\u67e5\u6cbb\u7406\u4e8b\u9879\u548c\u53d1\u5e03\u8ffd\u6eaf\u9879\u76ee\u3002",
        "Bench & Review": "\u68c0\u6d4b\u4e0e\u5ba1\u6838",
        "Bench & Testing": "\u68c0\u6d4b\u6267\u884c",
        "Bench Manual Review": "\u68c0\u6d4b\u4eba\u5de5\u5ba1\u6838",
        "Change Control": "\u53d8\u66f4\u63a7\u5236",
        "Change ready": "\u53d8\u66f4\u5f85\u786e\u8ba4",
        "Changes Ready": "\u5f85\u786e\u8ba4\u53d8\u66f4",
        "Changes Ready for Effectiveness": "\u5f85\u6709\u6548\u6027\u786e\u8ba4\u7684\u53d8\u66f4",
        "Check dispatch acknowledgement and release blockers.": "\u68c0\u67e5\u62a5\u544a\u53d1\u9001\u786e\u8ba4\u548c\u53d1\u5e03\u963b\u65ad\u9879\u3002",
        "Check high risks, nonconformance, and change readiness.": "\u68c0\u67e5\u9ad8\u98ce\u9669\u3001\u4e0d\u7b26\u5408\u9879\u548c\u5f85\u786e\u8ba4\u53d8\u66f4\u3002",
        "Check report dispatch acknowledgement before ending the cycle.": "\u7ed3\u675f\u6d41\u7a0b\u524d\u68c0\u67e5\u62a5\u544a\u53d1\u9001\u786e\u8ba4\u60c5\u51b5\u3002",
        "Check top-priority blockers.": "\u68c0\u67e5\u6700\u9ad8\u4f18\u5148\u7ea7\u963b\u65ad\u9879\u3002",
        "Choose Your Desk": "\u9009\u62e9\u4f60\u7684\u5de5\u4f5c\u53f0",
        "Clear Blockers": "\u6e05\u7406\u963b\u65ad\u9879",
        "Clear manual-review items before leaving the bench.": "\u79bb\u5f00\u68c0\u6d4b\u5de5\u4f5c\u53f0\u524d\u6e05\u7406\u4eba\u5de5\u5ba1\u6838\u9879\u76ee\u3002",
        "Clear requests to triage.": "\u6e05\u7406\u5f85\u5206\u8bca\u7533\u8bf7\u3002",
        "Clear requests waiting for triage.": "\u6e05\u7406\u7b49\u5f85\u5206\u8bca\u7684\u7533\u8bf7\u3002",
        "Clear results waiting for verification.": "\u6e05\u7406\u7b49\u5f85\u5ba1\u6838\u7684\u7ed3\u679c\u3002",
        "Close overdue waste or compliance follow-up before release.": "\u53d1\u5e03\u524d\u5173\u95ed\u903e\u671f\u5e9f\u5f03\u7269\u6216\u5408\u89c4\u8ddf\u8fdb\u4e8b\u9879\u3002",
        "Complete quote and preauthorization follow-up.": "\u5b8c\u6210\u62a5\u4ef7\u548c\u9884\u6388\u6743\u8ddf\u8fdb\u3002",
        "Confirm medical waste and dispatch follow-up are not overdue.": "\u786e\u8ba4\u533b\u7597\u5e9f\u5f03\u7269\u548c\u53d1\u9001\u8ddf\u8fdb\u6ca1\u6709\u903e\u671f\u3002",
        "Control Center": "\u63a7\u5236\u4e2d\u5fc3",
        "Create or correct requests only after blockers are gone.": "\u963b\u65ad\u9879\u6e05\u9664\u540e\u518d\u65b0\u5efa\u6216\u4fee\u6b63\u7533\u8bf7\u3002",
        "Daily Use": "\u65e5\u5e38\u4f7f\u7528",
        "Dispatch Follow-up": "\u53d1\u9001\u8ddf\u8fdb",
        "Display role is simplified to one primary desk even if your permissions inherit wider access. Use the other tabs when you need full cross-team navigation.": "\u5373\u4f7f\u4f60\u7684\u6743\u9650\u5305\u542b\u66f4\u5e7f\u8303\u56f4\uff0c\u663e\u793a\u89d2\u8272\u4e5f\u4f1a\u7b80\u5316\u4e3a\u4e00\u4e2a\u4e3b\u5de5\u4f5c\u53f0\u3002\u9700\u8981\u8de8\u56e2\u961f\u5bfc\u822a\u65f6\uff0c\u8bf7\u4f7f\u7528\u5176\u4ed6\u6807\u7b7e\u9875\u3002",
        "Draft cleanup": "\u8349\u7a3f\u6e05\u7406",
        "Exception Hub": "\u5f02\u5e38\u4e2d\u5fc3",
        "Exceptions": "\u5f02\u5e38",
        "External & Waste": "\u59d4\u5916\u4e0e\u5e9f\u5f03\u7269",
        "Finish by clearing manual review items.": "\u6700\u540e\u6e05\u7406\u4eba\u5de5\u5ba1\u6838\u9879\u76ee\u3002",
        "Focus on accession, worksheet execution, instrument runs, and any result that still needs bench-side attention.": "\u91cd\u70b9\u5904\u7406\u6807\u672c\u63a5\u6536\u3001\u5de5\u4f5c\u8868\u6267\u884c\u3001\u4eea\u5668\u8fd0\u884c\u4ee5\u53ca\u4ecd\u9700\u68c0\u6d4b\u7aef\u5904\u7406\u7684\u7ed3\u679c\u3002",
        "Focus on cross-team queue pressure, unresolved blockers, and escalations that span multiple roles.": "\u91cd\u70b9\u5173\u6ce8\u8de8\u56e2\u961f\u961f\u5217\u538b\u529b\u3001\u672a\u89e3\u51b3\u963b\u65ad\u9879\u4ee5\u53ca\u8de8\u89d2\u8272\u5347\u7ea7\u4e8b\u9879\u3002",
        "Focus on intake completeness, triage, quoting, and preauthorization before samples enter the bench.": "\u6807\u672c\u8fdb\u5165\u68c0\u6d4b\u5de5\u4f5c\u53f0\u524d\uff0c\u91cd\u70b9\u786e\u8ba4\u7533\u8bf7\u5b8c\u6574\u6027\u3001\u5206\u8bca\u3001\u62a5\u4ef7\u548c\u9884\u6388\u6743\u3002",
        "Focus on operational exceptions, QC failures, high risks, change effectiveness, and traceability follow-up.": "\u91cd\u70b9\u5904\u7406\u8fd0\u8425\u5f02\u5e38\u3001\u8d28\u63a7\u5931\u8d25\u3001\u9ad8\u98ce\u9669\u3001\u53d8\u66f4\u6709\u6548\u6027\u548c\u8ffd\u6eaf\u8ddf\u8fdb\u3002",
        "Focus on technical or medical verification and the release queues that can delay final reporting.": "\u91cd\u70b9\u5904\u7406\u6280\u672f\u6216\u533b\u5b66\u5ba1\u6838\uff0c\u4ee5\u53ca\u53ef\u80fd\u5ef6\u8fdf\u6700\u7ec8\u62a5\u544a\u7684\u53d1\u5e03\u961f\u5217\u3002",
        "Front Desk": "\u524d\u53f0",
        "General Shortcuts": "\u901a\u7528\u5feb\u6377\u5165\u53e3",
        "Governance": "\u6cbb\u7406",
        "Guidance": "\u6307\u5f15",
        "Handle blockers and assigned work before opening detailed menus.": "\u6253\u5f00\u8be6\u7ec6\u83dc\u5355\u524d\uff0c\u5148\u5904\u7406\u963b\u65ad\u9879\u548c\u5df2\u5206\u914d\u5de5\u4f5c\u3002",
        "High / Critical Risks": "\u9ad8 / \u4e25\u91cd\u98ce\u9669",
        "High Risk Hotlist": "\u9ad8\u98ce\u9669\u6e05\u5355",
        "High Risks": "\u9ad8\u98ce\u9669",
        "High risks": "\u9ad8\u98ce\u9669",
        "High-impact risks remain open and may affect safe release.": "\u9ad8\u5f71\u54cd\u98ce\u9669\u4ecd\u672a\u5173\u95ed\uff0c\u53ef\u80fd\u5f71\u54cd\u5b89\u5168\u53d1\u5e03\u3002",
        "In progress": "\u8fdb\u884c\u4e2d",
        "In-Progress Samples": "\u8fdb\u884c\u4e2d\u6807\u672c",
        "Institution requests are blocked until preauthorization is resolved.": "\u673a\u6784\u7533\u8bf7\u5728\u9884\u6388\u6743\u89e3\u51b3\u524d\u4f1a\u88ab\u963b\u65ad\u3002",
        "Instrument Runs": "\u4eea\u5668\u8fd0\u884c",
        "Intake": "\u63a5\u6536",
        "Lab Control Center": "\u5b9e\u9a8c\u5ba4\u63a7\u5236\u4e2d\u5fc3",
        "Lab Manager Desk": "\u5b9e\u9a8c\u5ba4\u7ecf\u7406\u5de5\u4f5c\u53f0",
        "Manager Desk": "\u7ecf\u7406\u5de5\u4f5c\u53f0",
        "Manager Snapshot": "\u7ecf\u7406\u5feb\u7167",
        "Manual Review Queue": "\u4eba\u5de5\u5ba1\u6838\u961f\u5217",
        "Manual review on bench": "\u68c0\u6d4b\u7aef\u4eba\u5de5\u5ba1\u6838",
        "Medical Testing, from Request to Report": "\u533b\u5b66\u68c0\u6d4b\uff1a\u4ece\u7533\u8bf7\u5230\u62a5\u544a",
        "Medical Waste": "\u533b\u7597\u5e9f\u5f03\u7269",
        "Medical waste is still pending disposal past target time.": "\u533b\u7597\u5e9f\u5f03\u7269\u8d85\u8fc7\u76ee\u6807\u65f6\u95f4\u4ecd\u5f85\u5904\u7f6e\u3002",
        "Move into worksheets and instrument runs.": "\u8fdb\u5165\u5de5\u4f5c\u8868\u548c\u4eea\u5668\u8fd0\u884c\u3002",
        "Move through worksheets and active runs.": "\u5904\u7406\u5de5\u4f5c\u8868\u548c\u6b63\u5728\u8fd0\u884c\u7684\u4efb\u52a1\u3002",
        "My Activities": "\u6211\u7684\u6d3b\u52a8",
        "My Assigned Activities": "\u5206\u914d\u7ed9\u6211\u7684\u6d3b\u52a8",
        "My Desk": "\u6211\u7684\u5de5\u4f5c\u53f0",
        "My Lab Activities": "\u6211\u7684\u5b9e\u9a8c\u5ba4\u6d3b\u52a8",
        "My Overdue Activities": "\u6211\u7684\u903e\u671f\u6d3b\u52a8",
        "My Overdue Lab Activities": "\u6211\u7684\u903e\u671f\u5b9e\u9a8c\u5ba4\u6d3b\u52a8",
        "New Request": "\u65b0\u5efa\u7533\u8bf7",
        "New Test Request": "\u65b0\u5efa\u68c0\u9a8c\u7533\u8bf7",
        "New requests still need completeness check and routing.": "\u65b0\u7533\u8bf7\u4ecd\u9700\u5b8c\u6574\u6027\u68c0\u67e5\u548c\u6d41\u8f6c\u3002",
        "Next steps:": "\u4e0b\u4e00\u6b65\uff1a",
        "No critical blockers right now": "\u5f53\u524d\u6ca1\u6709\u5173\u952e\u963b\u65ad\u9879",
        "Nonconformance / CAPA": "\u4e0d\u7b26\u5408\u9879 / CAPA",
        "Only then move to new request creation or draft cleanup.": "\u4e4b\u540e\u518d\u8fdb\u5165\u65b0\u7533\u8bf7\u521b\u5efa\u6216\u8349\u7a3f\u6e05\u7406\u3002",
        "Open Exceptions": "\u672a\u5173\u95ed\u5f02\u5e38",
        "Open tasks": "\u672a\u5b8c\u6210\u4efb\u52a1",
        "Open the highest-priority queue in the top section.": "\u6253\u5f00\u9876\u90e8\u533a\u57df\u4e2d\u6700\u9ad8\u4f18\u5148\u7ea7\u7684\u961f\u5217\u3002",
        "Operational Snapshot": "\u8fd0\u8425\u5feb\u7167",
        "Operational exceptions are waiting for assignment or closure.": "\u8fd0\u8425\u5f02\u5e38\u6b63\u5728\u7b49\u5f85\u5206\u914d\u6216\u5173\u95ed\u3002",
        "Overdue Samples": "\u903e\u671f\u6807\u672c",
        "Overdue Waste": "\u903e\u671f\u5e9f\u5f03\u7269",
        "Overdue Waste Batches": "\u903e\u671f\u5e9f\u5f03\u7269\u6279\u6b21",
        "Overdue samples": "\u903e\u671f\u6807\u672c",
        "Pending Preauthorizations": "\u5f85\u5904\u7406\u9884\u6388\u6743",
        "Preauthorization pending": "\u9884\u6388\u6743\u5f85\u5904\u7406",
        "Preauthorizations": "\u9884\u6388\u6743",
        "Primary Actions": "\u4e3b\u8981\u64cd\u4f5c",
        "QC / exception / NCR": "\u8d28\u63a7 / \u5f02\u5e38 / \u4e0d\u7b26\u5408",
        "QC Runs": "\u8d28\u63a7\u8fd0\u884c",
        "QC failures in the last 7 days may block release decisions.": "\u8fc7\u53bb 7 \u5929\u5185\u7684\u8d28\u63a7\u5931\u8d25\u53ef\u80fd\u963b\u65ad\u53d1\u5e03\u51b3\u7b56\u3002",
        "QC rejects": "\u8d28\u63a7\u62d2\u7edd",
        "Quality": "\u8d28\u91cf",
        "Quality Desk": "\u8d28\u91cf\u5de5\u4f5c\u53f0",
        "Quality Focus": "\u8d28\u91cf\u91cd\u70b9",
        "Quality Gates": "\u8d28\u91cf\u5173\u53e3",
        "Quote waiting": "\u7b49\u5f85\u62a5\u4ef7",
        "Receive Sample": "\u63a5\u6536\u6807\u672c",
        "Received": "\u5df2\u63a5\u6536",
        "Received Samples": "\u5df2\u63a5\u6536\u6807\u672c",
        "Recent QC Rejects": "\u8fd1\u671f\u8d28\u63a7\u62d2\u7edd",
        "Reception Desk": "\u524d\u53f0\u5de5\u4f5c\u53f0",
        "Reception Focus": "\u524d\u53f0\u91cd\u70b9",
        "Referral Lifecycle": "\u59d4\u5916\u751f\u547d\u5468\u671f",
        "Release Blockers": "\u53d1\u5e03\u963b\u65ad\u9879",
        "Release Blockers and Compliance": "\u53d1\u5e03\u963b\u65ad\u9879\u4e0e\u5408\u89c4",
        "Release Gate Blockers": "\u53d1\u5e03\u5173\u53e3\u963b\u65ad\u9879",
        "Release Gates": "\u53d1\u5e03\u5173\u53e3",
        "Release Safely": "\u5b89\u5168\u53d1\u5e03",
        "Release gates": "\u53d1\u5e03\u5173\u53e3",
        "Released reports were sent but still lack acknowledgement follow-up.": "\u5df2\u53d1\u5e03\u62a5\u544a\u5df2\u7ecf\u53d1\u9001\uff0c\u4f46\u4ecd\u7f3a\u5c11\u786e\u8ba4\u8ddf\u8fdb\u3002",
        "Reports Not Acknowledged": "\u672a\u786e\u8ba4\u62a5\u544a",
        "Reports not acknowledged": "\u672a\u786e\u8ba4\u62a5\u544a",
        "Request to Report": "\u4ece\u7533\u8bf7\u5230\u62a5\u544a",
        "Requests": "\u7533\u8bf7",
        "Requests to Quote": "\u5f85\u62a5\u4ef7\u7533\u8bf7",
        "Requests to Triage": "\u5f85\u5206\u8bca\u7533\u8bf7",
        "Resolve high risks and change-control blockers.": "\u89e3\u51b3\u9ad8\u98ce\u9669\u548c\u53d8\u66f4\u63a7\u5236\u963b\u65ad\u9879\u3002",
        "Resolve quote and payer approval items.": "\u89e3\u51b3\u62a5\u4ef7\u548c\u4ed8\u6b3e\u65b9\u6279\u51c6\u4e8b\u9879\u3002",
        "Results to Verify": "\u5f85\u5ba1\u6838\u7ed3\u679c",
        "Return to governance before report release.": "\u62a5\u544a\u53d1\u5e03\u524d\u56de\u5230\u6cbb\u7406\u4e8b\u9879\u3002",
        "Return to governance items before report release.": "\u62a5\u544a\u53d1\u5e03\u524d\u56de\u5230\u6cbb\u7406\u4e8b\u9879\u3002",
        "Review": "\u5ba1\u6838",
        "Review & Release": "\u5ba1\u6838\u4e0e\u53d1\u5e03",
        "Review QC reject and exception queues first.": "\u4f18\u5148\u5ba1\u6838\u8d28\u63a7\u62d2\u7edd\u548c\u5f02\u5e38\u961f\u5217\u3002",
        "Review manual-review and overdue samples.": "\u5ba1\u6838\u4eba\u5de5\u5ba1\u6838\u9879\u76ee\u548c\u903e\u671f\u6807\u672c\u3002",
        "Review manual-review backlog and overdue samples.": "\u5ba1\u6838\u79ef\u538b\u4eba\u5de5\u5ba1\u6838\u9879\u76ee\u548c\u903e\u671f\u6807\u672c\u3002",
        "Review open exceptions and QC rejects first.": "\u4f18\u5148\u5ba1\u6838\u672a\u5173\u95ed\u5f02\u5e38\u548c\u8d28\u63a7\u62d2\u7edd\u3002",
        "Reviewer Desk": "\u5ba1\u6838\u5de5\u4f5c\u53f0",
        "Reviewer Focus": "\u5ba1\u6838\u4eba\u5458\u91cd\u70b9",
        "Risk Register": "\u98ce\u9669\u767b\u8bb0",
        "Role Actions": "\u89d2\u8272\u64cd\u4f5c",
        "Runs open": "\u672a\u5173\u95ed\u8fd0\u884c",
        "Samples": "\u6807\u672c",
        "Samples are late against target TAT and should be reviewed first.": "\u6807\u672c\u5df2\u8d85\u8fc7\u76ee\u6807\u5468\u8f6c\u65f6\u95f4\uff0c\u5e94\u4f18\u5148\u5ba1\u6838\u3002",
        "Samples are received but not fully accessioned into bench work.": "\u6807\u672c\u5df2\u63a5\u6536\uff0c\u4f46\u5c1a\u672a\u5b8c\u5168\u8fdb\u5165\u68c0\u6d4b\u5de5\u4f5c\u3002",
        "Samples have open blocking release-gate items that must be resolved before reporting.": "\u6807\u672c\u5b58\u5728\u672a\u5173\u95ed\u7684\u53d1\u5e03\u5173\u53e3\u963b\u65ad\u9879\uff0c\u62a5\u544a\u524d\u5fc5\u987b\u89e3\u51b3\u3002",
        "Snapshot": "\u5feb\u7167",
        "Start from overdue or blocked items.": "\u4ece\u903e\u671f\u6216\u88ab\u963b\u65ad\u9879\u76ee\u5f00\u59cb\u3002",
        "Start from overdue, risk, QC, and verification blockers.": "\u4ece\u903e\u671f\u3001\u98ce\u9669\u3001\u8d28\u63a7\u548c\u5ba1\u6838\u963b\u65ad\u9879\u5f00\u59cb\u3002",
        "Start from received and in-progress samples.": "\u4ece\u5df2\u63a5\u6536\u548c\u8fdb\u884c\u4e2d\u6807\u672c\u5f00\u59cb\u3002",
        "Start from received or in-progress samples.": "\u4ece\u5df2\u63a5\u6536\u6216\u8fdb\u884c\u4e2d\u6807\u672c\u5f00\u59cb\u3002",
        "Step 1": "\u6b65\u9aa4 1",
        "Step 2": "\u6b65\u9aa4 2",
        "Step 3": "\u6b65\u9aa4 3",
        "Tasks already assigned to you are overdue and should be cleared before general queue work.": "\u5df2\u5206\u914d\u7ed9\u4f60\u7684\u4efb\u52a1\u5df2\u7ecf\u903e\u671f\uff0c\u5e94\u5728\u5904\u7406\u666e\u901a\u961f\u5217\u524d\u5148\u6e05\u7406\u3002",
        "Technical or medical verification is waiting before release.": "\u53d1\u5e03\u524d\u6b63\u5728\u7b49\u5f85\u6280\u672f\u6216\u533b\u5b66\u5ba1\u6838\u3002",
        "These results require analyst or reviewer attention before completion.": "\u8fd9\u4e9b\u7ed3\u679c\u5728\u5b8c\u6210\u524d\u9700\u8981\u68c0\u6d4b\u4eba\u5458\u6216\u5ba1\u6838\u4eba\u5458\u5904\u7406\u3002",
        "This page is the daily cockpit. Use it to decide what must be handled now, then jump directly to the correct queue without hunting through menus.": "\u672c\u9875\u662f\u65e5\u5e38\u5de5\u4f5c\u9a7e\u9a76\u8231\u3002\u7528\u5b83\u5224\u65ad\u5f53\u524d\u5fc5\u987b\u5904\u7406\u7684\u4e8b\u9879\uff0c\u5e76\u76f4\u63a5\u8df3\u8f6c\u5230\u6b63\u786e\u961f\u5217\uff0c\u65e0\u9700\u5728\u83dc\u5355\u4e2d\u53cd\u590d\u67e5\u627e\u3002",
        "To verify": "\u5f85\u5ba1\u6838",
        "Today First": "\u4eca\u65e5\u4f18\u5148\u5904\u7406",
        "Triage waiting": "\u7b49\u5f85\u5206\u8bca",
        "Use My Work for your role or Workflow Queues for cross-team work.": "\u6309\u4f60\u7684\u89d2\u8272\u4f7f\u7528\u201c\u6211\u7684\u5de5\u4f5c\u201d\uff0c\u8de8\u56e2\u961f\u5de5\u4f5c\u5219\u4f7f\u7528\u5de5\u4f5c\u6d41\u961f\u5217\u3002",
        "Use the Operations and Governance tabs below to continue routine work and preventive follow-up.": "\u4f7f\u7528\u4e0b\u65b9\u8fd0\u8425\u548c\u6cbb\u7406\u6807\u7b7e\u9875\u7ee7\u7eed\u65e5\u5e38\u5de5\u4f5c\u548c\u9884\u9632\u6027\u8ddf\u8fdb\u3002",
        "Use the snapshot tab to review throughput and bottlenecks.": "\u4f7f\u7528\u5feb\u7167\u6807\u7b7e\u9875\u67e5\u770b\u901a\u91cf\u548c\u74f6\u9888\u3002",
        "Use this page as your daily entry point and follow the priority list before switching into detailed menus.": "\u5c06\u672c\u9875\u4f5c\u4e3a\u65e5\u5e38\u5165\u53e3\uff0c\u5207\u6362\u5230\u8be6\u7ec6\u83dc\u5355\u524d\u5148\u6309\u4f18\u5148\u7ea7\u5217\u8868\u5904\u7406\u3002",
        "Use when a request is still at intake stage.": "\u5f53\u7533\u8bf7\u4ecd\u5904\u4e8e\u63a5\u6536\u9636\u6bb5\u65f6\u4f7f\u7528\u3002",
        "Use when quality, risk, or compliance can delay safe release.": "\u5f53\u8d28\u91cf\u3001\u98ce\u9669\u6216\u5408\u89c4\u4e8b\u9879\u53ef\u80fd\u5ef6\u8fdf\u5b89\u5168\u53d1\u5e03\u65f6\u4f7f\u7528\u3002",
        "Use when results are waiting for reviewer action or dispatch follow-up.": "\u5f53\u7ed3\u679c\u7b49\u5f85\u5ba1\u6838\u4eba\u5458\u5904\u7406\u6216\u53d1\u9001\u8ddf\u8fdb\u65f6\u4f7f\u7528\u3002",
        "Use when samples have entered accession, worksheet, or run execution.": "\u5f53\u6807\u672c\u5df2\u8fdb\u5165\u63a5\u6536\u3001\u5de5\u4f5c\u8868\u6216\u8fd0\u884c\u6267\u884c\u9636\u6bb5\u65f6\u4f7f\u7528\u3002",
        "Verify Results": "\u5ba1\u6838\u7ed3\u679c",
        "Work inside the tab closest to your role.": "\u5728\u6700\u63a5\u8fd1\u4f60\u89d2\u8272\u7684\u6807\u7b7e\u9875\u4e2d\u5de5\u4f5c\u3002",
        "Work inside the tab that matches your role.": "\u5728\u4e0e\u4f60\u89d2\u8272\u5339\u914d\u7684\u6807\u7b7e\u9875\u4e2d\u5de5\u4f5c\u3002",
        "Workflow Entry Points": "\u5de5\u4f5c\u6d41\u5165\u53e3",
        "Worksheets": "\u5de5\u4f5c\u8868",
        "You already have laboratory follow-up items assigned in the activity queue.": "\u6d3b\u52a8\u961f\u5217\u4e2d\u5df2\u6709\u5206\u914d\u7ed9\u4f60\u7684\u5b9e\u9a8c\u5ba4\u8ddf\u8fdb\u4e8b\u9879\u3002",
        "draft / triage / quote": "\u8349\u7a3f / \u5206\u8bca / \u62a5\u4ef7",
        "risk / change / waste": "\u98ce\u9669 / \u53d8\u66f4 / \u5e9f\u5f03\u7269",
        "verify / manual review": "\u5ba1\u6838 / \u4eba\u5de5\u5ba1\u6838"
    }
}


class LabControlCenterWizard(models.TransientModel):
    _name = "lab.control.center.wizard"
    _description = "Lab Control Center"
    _rec_name = "title"

    title = fields.Char(default=lambda self: self._cc_t("Control Center"), readonly=True)

    flow_html = fields.Html(compute="_compute_flow_html")
    guide_html = fields.Html(compute="_compute_guide_html")
    alert_html = fields.Html(compute="_compute_alert_html")
    workflow_html = fields.Html(compute="_compute_workflow_html")
    my_work_html = fields.Html(compute="_compute_my_work_html")

    request_draft_count = fields.Integer(string="Draft Requests", compute="_compute_metrics")
    request_triage_count = fields.Integer(string="Triage Requests", compute="_compute_metrics")
    request_quote_count = fields.Integer(string="Quote Requests", compute="_compute_metrics")
    request_approved_count = fields.Integer(string="Approved Requests", compute="_compute_metrics")

    sample_received_count = fields.Integer(string="Received Samples", compute="_compute_metrics")
    sample_in_progress_count = fields.Integer(string="In-Progress Samples", compute="_compute_metrics")
    sample_to_verify_count = fields.Integer(string="Results to Verify", compute="_compute_metrics")
    sample_overdue_count = fields.Integer(string="Overdue Samples", compute="_compute_metrics")

    analysis_manual_review_count = fields.Integer(string="Manual Review Items", compute="_compute_metrics")
    report_unacked_count = fields.Integer(string="Unacknowledged Reports", compute="_compute_metrics")
    release_gate_blocker_count = fields.Integer(string="Release Gate Blockers", compute="_compute_metrics")
    qc_reject_recent_count = fields.Integer(string="Recent QC Rejects", compute="_compute_metrics")
    task_open_count = fields.Integer(string="Open Tasks", compute="_compute_metrics")
    change_open_count = fields.Integer(string="Open Changes", compute="_compute_metrics")
    change_ready_count = fields.Integer(string="Changes Ready", compute="_compute_metrics")
    nonconformance_open_count = fields.Integer(string="Open Nonconformances", compute="_compute_metrics")
    risk_open_count = fields.Integer(string="Open Risks", compute="_compute_metrics")
    risk_high_count = fields.Integer(string="High Risks", compute="_compute_metrics")
    waste_open_count = fields.Integer(string="Open Waste Batches", compute="_compute_metrics")
    waste_overdue_count = fields.Integer(string="Overdue Waste Batches", compute="_compute_metrics")
    my_activity_count = fields.Integer(string="My Activities", compute="_compute_metrics")
    my_activity_overdue_count = fields.Integer(string="My Overdue Activities", compute="_compute_metrics")
    display_role = fields.Selection(
        [
            ("reception", "Reception"),
            ("analyst", "Analyst"),
            ("reviewer", "Reviewer"),
            ("quality", "Quality"),
            ("manager", "Manager"),
            ("general", "General"),
        ],
        compute="_compute_role_flags",
    )

    is_reception_user = fields.Boolean(compute="_compute_role_flags")
    is_analyst_user = fields.Boolean(compute="_compute_role_flags")
    is_reviewer_user = fields.Boolean(compute="_compute_role_flags")
    is_quality_user = fields.Boolean(compute="_compute_role_flags")
    is_manager_user = fields.Boolean(compute="_compute_role_flags")


    @api.model
    def _cc_translation_map(self):
        lang = self.env.context.get("lang") or self.env.user.lang or "en_US"
        translations = CONTROL_CENTER_TEXT_TRANSLATIONS.get(lang)
        if not translations and lang.startswith("zh"):
            translations = CONTROL_CENTER_TEXT_TRANSLATIONS.get("zh_CN")
        if not translations and lang.startswith("th"):
            translations = CONTROL_CENTER_TEXT_TRANSLATIONS.get("th_TH")
        return translations or {}

    @api.model
    def _cc_t(self, source):
        translations = self._cc_translation_map()
        if source in translations:
            return translations[source]
        return _(source)

    @api.model
    def _cc_xml_escape(self, value):
        return (
            value.replace("&", "&amp;")
            .replace('"', "&quot;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )

    @api.model
    def _cc_translate_view_arch(self, arch):
        if not arch:
            return arch
        for source, target in self._cc_translation_map().items():
            escaped_source = self._cc_xml_escape(source)
            escaped_target = self._cc_xml_escape(target)
            arch = arch.replace(f'string="{escaped_source}"', f'string="{escaped_target}"')
            arch = arch.replace(f'>{escaped_source}<', f'>{escaped_target}<')
        return arch

    @api.model
    def get_view(self, view_id=None, view_type="form", **options):
        result = super().get_view(view_id=view_id, view_type=view_type, **options)
        if view_type == "form" and result.get("arch"):
            result["arch"] = self._cc_translate_view_arch(result["arch"])
        return result

    @api.model
    def get_views(self, views, options=None):
        result = super().get_views(views, options=options)
        for key, view_data in (result.get("views") or {}).items():
            view_type = key if isinstance(key, str) else view_data.get("type")
            if view_type == "form" and view_data.get("arch"):
                view_data["arch"] = self._cc_translate_view_arch(view_data["arch"])
        return result

    @api.model
    def _company_domain(self, model_name):
        model = self.env[model_name]
        if "company_id" in model._fields:
            return [("company_id", "=", self.env.company.id)]
        return []

    @api.depends_context("uid")
    def _compute_role_flags(self):
        for rec in self:
            role = rec._primary_role_key()
            rec.display_role = role
            rec.is_reception_user = role == "reception"
            rec.is_analyst_user = role == "analyst"
            rec.is_reviewer_user = role == "reviewer"
            rec.is_quality_user = role == "quality"
            rec.is_manager_user = role == "manager"

    @api.model
    def _lab_activity_models(self):
        return [
            "lab.test.request",
            "lab.sample",
            "lab.sample.analysis",
            "lab.worksheet",
            "lab.instrument.run",
            "lab.operation.exception",
            "lab.change.control",
            "lab.nonconformance",
            "lab.risk.register",
            "lab.medical.waste.batch",
            "lab.referral.order",
            "lab.request.invoice",
            "lab.instrument.calibration",
            "lab.sanitation.plan",
            "lab.sanitation.log",
        ]

    def _primary_role_key(self):
        self.ensure_one()
        user = self.env.user
        if user.has_group("laboratory_management.group_lab_manager"):
            return "manager"
        if user.has_group("laboratory_management.group_lab_quality_manager"):
            return "quality"
        if user.has_group("laboratory_management.group_lab_reviewer"):
            return "reviewer"
        if user.has_group("laboratory_management.group_lab_analyst"):
            return "analyst"
        if user.has_group("laboratory_management.group_lab_reception"):
            return "reception"
        return "general"

    def _metric_value(self, field_name):
        self.ensure_one()
        return int(getattr(self, field_name, 0) or 0)

    def _priority_items(self):
        self.ensure_one()
        user = self.env.user
        items = [
            {
                "key": "my_activity_overdue",
                "label": self._cc_t("My Overdue Activities"),
                "count": self.my_activity_overdue_count,
                "hint": self._cc_t("Tasks already assigned to you are overdue and should be cleared before general queue work."),
            },
            {
                "key": "my_activity",
                "label": self._cc_t("My Assigned Activities"),
                "count": self.my_activity_count,
                "hint": self._cc_t("You already have laboratory follow-up items assigned in the activity queue."),
            },
            {
                "key": "sample_overdue",
                "label": self._cc_t("Overdue Samples"),
                "count": self.sample_overdue_count,
                "hint": self._cc_t("Samples are late against target TAT and should be reviewed first."),
            },
            {
                "key": "sample_to_verify",
                "label": self._cc_t("Results to Verify"),
                "count": self.sample_to_verify_count,
                "hint": self._cc_t("Technical or medical verification is waiting before release."),
            },
            {
                "key": "manual_review",
                "label": self._cc_t("Manual Review Queue"),
                "count": self.analysis_manual_review_count,
                "hint": self._cc_t("These results require analyst or reviewer attention before completion."),
            },
            {
                "key": "request_triage",
                "label": self._cc_t("Requests to Triage"),
                "count": self.request_triage_count,
                "hint": self._cc_t("New requests still need completeness check and routing."),
            },
            {
                "key": "sample_received",
                "label": self._cc_t("Received Samples"),
                "count": self.sample_received_count,
                "hint": self._cc_t("Samples are received but not fully accessioned into bench work."),
            },
            {
                "key": "risk_high",
                "label": self._cc_t("High / Critical Risks"),
                "count": self.risk_high_count,
                "hint": self._cc_t("High-impact risks remain open and may affect safe release."),
            },
            {
                "key": "exception_open",
                "label": self._cc_t("Open Exceptions"),
                "count": self._metric_value("exception_open_count"),
                "hint": self._cc_t("Operational exceptions are waiting for assignment or closure."),
            },
            {
                "key": "release_gate_blockers",
                "label": self._cc_t("Release Gate Blockers"),
                "count": self.release_gate_blocker_count,
                "hint": self._cc_t("Samples have open blocking release-gate items that must be resolved before reporting."),
            },
            {
                "key": "qc_reject_recent",
                "label": self._cc_t("Recent QC Rejects"),
                "count": self.qc_reject_recent_count,
                "hint": self._cc_t("QC failures in the last 7 days may block release decisions."),
            },
            {
                "key": "change_ready",
                "label": self._cc_t("Changes Ready for Effectiveness"),
                "count": self.change_ready_count,
                "hint": self._cc_t("Approved changes are waiting for final effectiveness decision."),
            },
            {
                "key": "report_unacked",
                "label": self._cc_t("Reports Not Acknowledged"),
                "count": self.report_unacked_count,
                "hint": self._cc_t("Released reports were sent but still lack acknowledgement follow-up."),
            },
            {
                "key": "waste_overdue",
                "label": self._cc_t("Overdue Waste Batches"),
                "count": self.waste_overdue_count,
                "hint": self._cc_t("Medical waste is still pending disposal past target time."),
            },
            {
                "key": "preauth_pending",
                "label": self._cc_t("Pending Preauthorizations"),
                "count": self._metric_value("preauthorization_pending_count"),
                "hint": self._cc_t("Institution requests are blocked until preauthorization is resolved."),
            },
        ]

        weights = {
            "my_activity_overdue": 125,
            "my_activity": 100,
            "sample_overdue": 120,
            "risk_high": 115,
            "qc_reject_recent": 112,
            "exception_open": 108,
            "release_gate_blockers": 106,
            "sample_to_verify": 102,
            "manual_review": 98,
            "request_triage": 92,
            "sample_received": 88,
            "change_ready": 85,
            "report_unacked": 80,
            "waste_overdue": 78,
            "preauth_pending": 72,
        }

        if user.has_group("laboratory_management.group_lab_reception"):
            weights["my_activity_overdue"] += 18
            weights["my_activity"] += 12
            weights["request_triage"] += 30
            weights["preauth_pending"] += 18
        if user.has_group("laboratory_management.group_lab_analyst"):
            weights["my_activity_overdue"] += 18
            weights["my_activity"] += 10
            weights["sample_received"] += 28
            weights["manual_review"] += 18
        if user.has_group("laboratory_management.group_lab_reviewer"):
            weights["my_activity_overdue"] += 24
            weights["my_activity"] += 16
            weights["sample_to_verify"] += 32
            weights["release_gate_blockers"] += 26
            weights["manual_review"] += 24
            weights["report_unacked"] += 8
        if user.has_group("laboratory_management.group_lab_quality_manager"):
            weights["my_activity_overdue"] += 22
            weights["my_activity"] += 14
            weights["risk_high"] += 30
            weights["qc_reject_recent"] += 24
            weights["change_ready"] += 20
            weights["waste_overdue"] += 12

        ranked = [item for item in items if item["count"]]
        ranked.sort(key=lambda item: (weights.get(item["key"], 0), item["count"]), reverse=True)
        return ranked

    def _compute_metrics(self):
        request_obj = self.env["lab.test.request"]
        sample_obj = self.env["lab.sample"]
        analysis_obj = self.env["lab.sample.analysis"]
        dispatch_obj = self.env["lab.report.dispatch"]
        release_blocker_obj = self.env["lab.release.blocker"]
        qc_obj = self.env["lab.qc.run"]
        task_obj = self.env["lab.workstation.task"]
        change_obj = self.env["lab.change.control"]
        nc_obj = self.env["lab.nonconformance"]
        risk_obj = self.env["lab.risk.register"]
        waste_obj = self.env["lab.medical.waste.batch"]
        activity_obj = self.env["mail.activity"]

        req_company = self._company_domain("lab.test.request")
        sample_company = self._company_domain("lab.sample")
        analysis_company = self._company_domain("lab.sample.analysis")
        dispatch_company = self._company_domain("lab.report.dispatch")
        release_blocker_company = self._company_domain("lab.release.blocker")
        qc_company = self._company_domain("lab.qc.run")
        task_company = self._company_domain("lab.workstation.task")
        change_company = self._company_domain("lab.change.control")
        nc_company = self._company_domain("lab.nonconformance")
        risk_company = self._company_domain("lab.risk.register")
        waste_company = self._company_domain("lab.medical.waste.batch")

        recent_qc_date = fields.Datetime.subtract(fields.Datetime.now(), days=7)
        today = fields.Date.context_today(self)
        activity_domain = [
            ("user_id", "=", self.env.user.id),
            ("res_model", "in", self._lab_activity_models()),
        ]

        for rec in self:
            rec.request_draft_count = request_obj.search_count(req_company + [("state", "=", "draft")])
            rec.request_triage_count = request_obj.search_count(req_company + [("state", "in", ("submitted", "triage"))])
            rec.request_quote_count = request_obj.search_count(req_company + [("state", "=", "quoted")])
            rec.request_approved_count = request_obj.search_count(req_company + [("state", "=", "approved")])

            rec.sample_received_count = sample_obj.search_count(sample_company + [("state", "=", "received")])
            rec.sample_in_progress_count = sample_obj.search_count(sample_company + [("state", "=", "in_progress")])
            rec.sample_to_verify_count = sample_obj.search_count(sample_company + [("state", "=", "to_verify")])
            rec.sample_overdue_count = sample_obj.search_count(sample_company + [("is_overdue", "=", True)])

            rec.analysis_manual_review_count = analysis_obj.search_count(
                analysis_company + [("needs_manual_review", "=", True), ("state", "in", ("assigned", "done"))]
            )
            rec.report_unacked_count = dispatch_obj.search_count(dispatch_company + [("state", "in", ("sent", "viewed", "downloaded"))])
            rec.release_gate_blocker_count = release_blocker_obj.search_count(
                release_blocker_company + [("state", "=", "open"), ("blocking", "=", True)]
            )
            rec.qc_reject_recent_count = qc_obj.search_count(qc_company + [("run_date", ">=", recent_qc_date), ("status", "=", "reject")])
            rec.task_open_count = task_obj.search_count(task_company + [("state", "in", ("open", "in_progress"))])
            rec.change_open_count = change_obj.search_count(
                change_company + [("state", "in", ("impact", "approval", "approved", "implementation", "validation", "effective"))]
            )
            rec.change_ready_count = change_obj.search_count(
                change_company + [("effective_ready", "=", True), ("state", "in", ("approved", "implementation", "validation"))]
            )
            rec.nonconformance_open_count = nc_obj.search_count(nc_company + [("state", "not in", ("closed", "cancel"))])
            rec.risk_open_count = risk_obj.search_count(risk_company + [("state", "not in", ("closed", "accepted", "cancel"))])
            rec.risk_high_count = risk_obj.search_count(risk_company + [("state", "not in", ("closed", "accepted", "cancel")), ("risk_level", "in", ("high", "critical"))])
            rec.waste_open_count = waste_obj.search_count(waste_company + [("state", "not in", ("disposed", "cancel"))])
            rec.waste_overdue_count = waste_obj.search_count(waste_company + [("is_overdue", "=", True)])
            rec.my_activity_count = activity_obj.search_count(activity_domain)
            rec.my_activity_overdue_count = activity_obj.search_count(activity_domain + [("date_deadline", "<", today)])


    def _compute_flow_html(self):
        for rec in self:
            labels = {
                "title": self._cc_t("Medical Testing, from Request to Report"),
                "subtitle": self._cc_t(
                    "This page is the daily cockpit. Use it to decide what must be handled now, "
                    "then jump directly to the correct queue without hunting through menus."
                ),
                "step_1": self._cc_t("Step 1"),
                "clear_blockers": self._cc_t("Clear Blockers"),
                "clear_blockers_hint": self._cc_t("Start from overdue, risk, QC, and verification blockers."),
                "step_2": self._cc_t("Step 2"),
                "choose_desk": self._cc_t("Choose Your Desk"),
                "choose_desk_hint": self._cc_t("Use My Work for your role or Workflow Queues for cross-team work."),
                "step_3": self._cc_t("Step 3"),
                "release_safely": self._cc_t("Release Safely"),
                "release_safely_hint": self._cc_t("Before reporting, check governance and release traceability items."),
                "intake": self._cc_t("Intake"),
                "intake_hint": self._cc_t("draft / triage / quote"),
                "review": self._cc_t("Review"),
                "review_hint": self._cc_t("verify / manual review"),
                "quality": self._cc_t("Quality"),
                "quality_hint": self._cc_t("QC / exception / NCR"),
                "governance": self._cc_t("Governance"),
                "governance_hint": self._cc_t("risk / change / waste"),
            }
            rec.flow_html = """
<div class="lab-cc-control-center-marker" style="border:1px solid #cdddf1;border-radius:16px;padding:18px;background:linear-gradient(135deg,#f7fbff 0%%,#eaf3ff 100%%);">
  <div style="display:grid;grid-template-columns:1.5fr 1fr;gap:18px;align-items:stretch;">
    <div>
      <div style="font-size:22px;font-weight:800;color:#15345f;">%(title)s</div>
      <div style="font-size:13px;color:#50627c;margin-top:6px;max-width:760px;">%(subtitle)s</div>
      <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:14px;">
        <div style="background:#fff;border:1px solid #d9e5f7;border-radius:12px;padding:12px;">
          <div style="font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#60748f;">%(step_1)s</div>
          <div style="font-weight:800;color:#173b77;margin-top:2px;">%(clear_blockers)s</div>
          <div style="font-size:12px;color:#5a6d88;margin-top:4px;">%(clear_blockers_hint)s</div>
        </div>
        <div style="background:#fff;border:1px solid #d9e5f7;border-radius:12px;padding:12px;">
          <div style="font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#60748f;">%(step_2)s</div>
          <div style="font-weight:800;color:#173b77;margin-top:2px;">%(choose_desk)s</div>
          <div style="font-size:12px;color:#5a6d88;margin-top:4px;">%(choose_desk_hint)s</div>
        </div>
        <div style="background:#fff;border:1px solid #d9e5f7;border-radius:12px;padding:12px;">
          <div style="font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#60748f;">%(step_3)s</div>
          <div style="font-weight:800;color:#173b77;margin-top:2px;">%(release_safely)s</div>
          <div style="font-size:12px;color:#5a6d88;margin-top:4px;">%(release_safely_hint)s</div>
        </div>
      </div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;">
      <div style="border-radius:14px;background:#123b69;color:#fff;padding:14px;">
        <div style="font-size:12px;opacity:.76;">%(intake)s</div>
        <div style="font-size:28px;font-weight:800;margin-top:2px;">%(requests)s</div>
        <div style="font-size:12px;opacity:.8;">%(intake_hint)s</div>
      </div>
      <div style="border-radius:14px;background:#1f66a8;color:#fff;padding:14px;">
        <div style="font-size:12px;opacity:.76;">%(review)s</div>
        <div style="font-size:28px;font-weight:800;margin-top:2px;">%(verify)s</div>
        <div style="font-size:12px;opacity:.8;">%(review_hint)s</div>
      </div>
      <div style="border-radius:14px;background:#fff;border:1px solid #d9e5f7;color:#173b77;padding:14px;">
        <div style="font-size:12px;color:#60748f;">%(quality_label)s</div>
        <div style="font-size:28px;font-weight:800;margin-top:2px;">%(quality)s</div>
        <div style="font-size:12px;color:#60748f;">%(quality_hint)s</div>
      </div>
      <div style="border-radius:14px;background:#fff;border:1px solid #d9e5f7;color:#173b77;padding:14px;">
        <div style="font-size:12px;color:#60748f;">%(governance_label)s</div>
        <div style="font-size:28px;font-weight:800;margin-top:2px;">%(governance)s</div>
        <div style="font-size:12px;color:#60748f;">%(governance_hint)s</div>
      </div>
    </div>
  </div>
</div>
""" % {
                **labels,
                "requests": rec.request_draft_count + rec.request_triage_count + rec.request_quote_count,
                "verify": rec.sample_to_verify_count + rec.analysis_manual_review_count,
                "quality_label": labels["quality"],
                "quality": rec.release_gate_blocker_count + rec.qc_reject_recent_count + rec.nonconformance_open_count + rec._metric_value("exception_open_count"),
                "governance_label": labels["governance"],
                "governance": rec.change_open_count + rec.risk_open_count + rec.waste_open_count,
            }


    def _compute_workflow_html(self):
        for rec in self:
            labels = {
                "front_desk": self._cc_t("Front Desk"),
                "front_hint": self._cc_t("Use when a request is still at intake stage."),
                "draft_cleanup": self._cc_t("Draft cleanup"),
                "triage_waiting": self._cc_t("Triage waiting"),
                "quote_waiting": self._cc_t("Quote waiting"),
                "preauth_pending": self._cc_t("Preauthorization pending"),
                "bench_testing": self._cc_t("Bench & Testing"),
                "bench_hint": self._cc_t("Use when samples have entered accession, worksheet, or run execution."),
                "received": self._cc_t("Received"),
                "in_progress": self._cc_t("In progress"),
                "runs_open": self._cc_t("Runs open"),
                "manual_review_on_bench": self._cc_t("Manual review on bench"),
                "review_release": self._cc_t("Review & Release"),
                "review_hint": self._cc_t("Use when results are waiting for reviewer action or dispatch follow-up."),
                "to_verify": self._cc_t("To verify"),
                "release_gates": self._cc_t("Release gates"),
                "overdue_samples": self._cc_t("Overdue samples"),
                "reports_not_acknowledged": self._cc_t("Reports not acknowledged"),
                "open_tasks": self._cc_t("Open tasks"),
                "governance": self._cc_t("Governance"),
                "governance_hint": self._cc_t("Use when quality, risk, or compliance can delay safe release."),
                "exceptions": self._cc_t("Exceptions"),
                "qc_rejects": self._cc_t("QC rejects"),
                "high_risks": self._cc_t("High risks"),
                "change_ready": self._cc_t("Change ready"),
            }
            rec.workflow_html = """
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;">
  <div style="border:1px solid #dbe4f0;border-radius:12px;padding:12px;background:#ffffff;">
    <div style="font-weight:700;color:#183153;">%(front_desk)s</div>
    <div style="font-size:12px;color:#526783;margin-top:4px;">%(front_hint)s</div>
    <ul style="margin:8px 0 0 16px;padding:0;color:#445a78;font-size:12px;">
      <li>%(draft_cleanup)s: %(draft)s</li>
      <li>%(triage_waiting)s: %(triage)s</li>
      <li>%(quote_waiting)s: %(quote)s</li>
      <li>%(preauth_pending)s: %(preauth)s</li>
    </ul>
  </div>
  <div style="border:1px solid #dbe4f0;border-radius:12px;padding:12px;background:#ffffff;">
    <div style="font-weight:700;color:#183153;">%(bench_testing)s</div>
    <div style="font-size:12px;color:#526783;margin-top:4px;">%(bench_hint)s</div>
    <ul style="margin:8px 0 0 16px;padding:0;color:#445a78;font-size:12px;">
      <li>%(received)s: %(received_count)s</li>
      <li>%(in_progress)s: %(in_progress_count)s</li>
      <li>%(runs_open)s: %(runs)s</li>
      <li>%(manual_review_on_bench)s: %(manual)s</li>
    </ul>
  </div>
  <div style="border:1px solid #dbe4f0;border-radius:12px;padding:12px;background:#ffffff;">
    <div style="font-weight:700;color:#183153;">%(review_release)s</div>
    <div style="font-size:12px;color:#526783;margin-top:4px;">%(review_hint)s</div>
    <ul style="margin:8px 0 0 16px;padding:0;color:#445a78;font-size:12px;">
      <li>%(to_verify)s: %(verify)s</li>
      <li>%(release_gates)s: %(release_gates_count)s</li>
      <li>%(overdue_samples)s: %(overdue)s</li>
      <li>%(reports_not_acknowledged)s: %(dispatch)s</li>
      <li>%(open_tasks)s: %(tasks)s</li>
    </ul>
  </div>
  <div style="border:1px solid #dbe4f0;border-radius:12px;padding:12px;background:#ffffff;">
    <div style="font-weight:700;color:#183153;">%(governance)s</div>
    <div style="font-size:12px;color:#526783;margin-top:4px;">%(governance_hint)s</div>
    <ul style="margin:8px 0 0 16px;padding:0;color:#445a78;font-size:12px;">
      <li>%(exceptions)s: %(exceptions_count)s</li>
      <li>%(qc_rejects)s: %(qc)s</li>
      <li>%(high_risks)s: %(risk)s</li>
      <li>%(change_ready)s: %(change)s</li>
    </ul>
  </div>
</div>
""" % {
                **labels,
                "draft": rec.request_draft_count,
                "triage": rec.request_triage_count,
                "quote": rec.request_quote_count,
                "preauth": rec._metric_value("preauthorization_pending_count"),
                "received_count": rec.sample_received_count,
                "in_progress_count": rec.sample_in_progress_count,
                "runs": rec._metric_value("run_open_count"),
                "manual": rec.analysis_manual_review_count,
                "verify": rec.sample_to_verify_count,
                "release_gates_count": rec.release_gate_blocker_count,
                "overdue": rec.sample_overdue_count,
                "dispatch": rec.report_unacked_count,
                "tasks": rec.task_open_count,
                "exceptions_count": rec._metric_value("exception_open_count"),
                "qc": rec.qc_reject_recent_count,
                "risk": rec.risk_high_count,
                "change": rec.change_ready_count,
            }

    def _compute_my_work_html(self):
        role_text = {
            "reception": {
                "title": self._cc_t("Reception Desk"),
                "summary": self._cc_t("Focus on intake completeness, triage, quoting, and preauthorization before samples enter the bench."),
                "steps": [
                    self._cc_t("Clear requests to triage."),
                    self._cc_t("Resolve quote and payer approval items."),
                    self._cc_t("Create or correct requests only after blockers are gone."),
                ],
            },
            "analyst": {
                "title": self._cc_t("Analyst Bench"),
                "summary": self._cc_t("Focus on accession, worksheet execution, instrument runs, and any result that still needs bench-side attention."),
                "steps": [
                    self._cc_t("Start from received or in-progress samples."),
                    self._cc_t("Move through worksheets and active runs."),
                    self._cc_t("Finish by clearing manual review items."),
                ],
            },
            "reviewer": {
                "title": self._cc_t("Reviewer Desk"),
                "summary": self._cc_t("Focus on technical or medical verification and the release queues that can delay final reporting."),
                "steps": [
                    self._cc_t("Clear results waiting for verification."),
                    self._cc_t("Review manual-review and overdue samples."),
                    self._cc_t("Check dispatch acknowledgement and release blockers."),
                ],
            },
            "quality": {
                "title": self._cc_t("Quality Desk"),
                "summary": self._cc_t("Focus on operational exceptions, QC failures, high risks, change effectiveness, and traceability follow-up."),
                "steps": [
                    self._cc_t("Review open exceptions and QC rejects first."),
                    self._cc_t("Resolve high risks and change-control blockers."),
                    self._cc_t("Close overdue waste or compliance follow-up before release."),
                ],
            },
            "manager": {
                "title": self._cc_t("Lab Manager Desk"),
                "summary": self._cc_t("Focus on cross-team queue pressure, unresolved blockers, and escalations that span multiple roles."),
                "steps": [
                    self._cc_t("Check top-priority blockers."),
                    self._cc_t("Balance front desk, bench, and governance workload."),
                    self._cc_t("Use the snapshot tab to review throughput and bottlenecks."),
                ],
            },
            "general": {
                "title": self._cc_t("My Desk"),
                "summary": self._cc_t("Use this page as your daily entry point and follow the priority list before switching into detailed menus."),
                "steps": [
                    self._cc_t("Start from overdue or blocked items."),
                    self._cc_t("Work inside the tab closest to your role."),
                    self._cc_t("Return to governance before report release."),
                ],
            },
        }
        metric_map = {
            "reception": [
                (self._cc_t("Requests to Triage"), "request_triage_count"),
                (self._cc_t("Requests to Quote"), "request_quote_count"),
                (self._cc_t("Pending Preauthorizations"), "preauthorization_pending_count"),
                (self._cc_t("My Lab Activities"), "my_activity_count"),
            ],
            "analyst": [
                (self._cc_t("Received Samples"), "sample_received_count"),
                (self._cc_t("In-Progress Samples"), "sample_in_progress_count"),
                (self._cc_t("Bench Manual Review"), "analysis_manual_review_count"),
                (self._cc_t("My Lab Activities"), "my_activity_count"),
            ],
            "reviewer": [
                (self._cc_t("Results to Verify"), "sample_to_verify_count"),
                (self._cc_t("Release Gate Blockers"), "release_gate_blocker_count"),
                (self._cc_t("Manual Review Queue"), "analysis_manual_review_count"),
                (self._cc_t("Overdue Samples"), "sample_overdue_count"),
                (self._cc_t("My Overdue Activities"), "my_activity_overdue_count"),
            ],
            "quality": [
                (self._cc_t("Open Exceptions"), "exception_open_count"),
                (self._cc_t("Recent QC Rejects"), "qc_reject_recent_count"),
                (self._cc_t("High Risks"), "risk_high_count"),
                (self._cc_t("Changes Ready"), "change_ready_count"),
            ],
            "manager": [
                (self._cc_t("Requests to Triage"), "request_triage_count"),
                (self._cc_t("Results to Verify"), "sample_to_verify_count"),
                (self._cc_t("Release Gate Blockers"), "release_gate_blocker_count"),
                (self._cc_t("High Risks"), "risk_high_count"),
                (self._cc_t("Open Exceptions"), "exception_open_count"),
            ],
            "general": [
                (self._cc_t("My Lab Activities"), "my_activity_count"),
                (self._cc_t("My Overdue Activities"), "my_activity_overdue_count"),
                (self._cc_t("Overdue Samples"), "sample_overdue_count"),
                (self._cc_t("High Risks"), "risk_high_count"),
            ],
        }
        for rec in self:
            role_key = rec._primary_role_key()
            role_info = role_text[role_key]
            metrics = "".join(
                """
<div style="border:1px solid #dbe4f0;border-radius:10px;padding:10px;background:#fff;">
  <div style="font-size:12px;color:#60748f;">%(label)s</div>
  <div style="font-size:22px;font-weight:700;color:#183153;margin-top:3px;">%(count)s</div>
</div>
"""
                % {"label": label, "count": rec._metric_value(field_name)}
                for label, field_name in metric_map[role_key]
            )
            steps = "".join("<li>%s</li>" % step for step in role_info["steps"])
            rec.my_work_html = """
<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:12px;">
  <div style="border:1px solid #dbe4f0;border-radius:12px;padding:14px;background:linear-gradient(135deg,#fdfefe 0%%,#f3f7ff 100%%);">
    <div style="font-size:18px;font-weight:700;color:#183153;">%(title)s</div>
    <div style="font-size:12px;color:#526783;margin-top:6px;">%(summary)s</div>
    <div style="margin-top:8px;font-size:11px;color:#6a7e99;">%(display_role_help)s</div>
    <div style="margin-top:10px;font-size:12px;color:#445a78;">
      <strong>%(next_steps_label)s</strong>
      <ol style="margin:8px 0 0 18px;padding:0;">%(steps)s</ol>
    </div>
  </div>
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;">%(metrics)s</div>
</div>
""" % {
                "title": role_info["title"],
                "summary": role_info["summary"],
                "display_role_help": self._cc_t("Display role is simplified to one primary desk even if your permissions inherit wider access. Use the other tabs when you need full cross-team navigation."),
                "next_steps_label": self._cc_t("Next steps:"),
                "steps": steps,
                "metrics": metrics,
            }


    def _compute_guide_html(self):
        def role_card(title, steps):
            items = "".join("<li>%s</li>" % step for step in steps)
            return """
<div style="border:1px solid #d9e5f7;border-radius:10px;padding:10px;background:#fff;">
  <div style="font-weight:700;color:#1f365c;">%s</div>
  <ol style="margin:8px 0 0 18px;padding:0;color:#4c6280;font-size:12px;">%s</ol>
</div>
""" % (title, items)

        for rec in self:
            role_cards = []
            if rec.env.user.has_group("laboratory_management.group_lab_reception"):
                role_cards.append(
                    role_card(
                        self._cc_t("Reception Focus"),
                        [
                            self._cc_t("Clear requests waiting for triage."),
                            self._cc_t("Complete quote and preauthorization follow-up."),
                            self._cc_t("Only then move to new request creation or draft cleanup."),
                        ],
                    )
                )
            if rec.env.user.has_group("laboratory_management.group_lab_analyst"):
                role_cards.append(
                    role_card(
                        self._cc_t("Analyst Focus"),
                        [
                            self._cc_t("Start from received and in-progress samples."),
                            self._cc_t("Move into worksheets and instrument runs."),
                            self._cc_t("Clear manual-review items before leaving the bench."),
                        ],
                    )
                )
            if rec.env.user.has_group("laboratory_management.group_lab_reviewer"):
                role_cards.append(
                    role_card(
                        self._cc_t("Reviewer Focus"),
                        [
                            self._cc_t("Clear results waiting for verification."),
                            self._cc_t("Review manual-review backlog and overdue samples."),
                            self._cc_t("Check report dispatch acknowledgement before ending the cycle."),
                        ],
                    )
                )
            if rec.env.user.has_group("laboratory_management.group_lab_quality_manager"):
                role_cards.append(
                    role_card(
                        self._cc_t("Quality Focus"),
                        [
                            self._cc_t("Review QC reject and exception queues first."),
                            self._cc_t("Check high risks, nonconformance, and change readiness."),
                            self._cc_t("Confirm medical waste and dispatch follow-up are not overdue."),
                        ],
                    )
                )
            if not role_cards:
                role_cards.append(
                    role_card(
                        self._cc_t("Daily Use"),
                        [
                            self._cc_t("Open the highest-priority queue in the top section."),
                            self._cc_t("Work inside the tab that matches your role."),
                            self._cc_t("Return to governance items before report release."),
                        ],
                    )
                )
            rec.guide_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;">%s</div>' % "".join(role_cards)

    def _compute_alert_html(self):
        for rec in self:
            cards = []
            for idx, item in enumerate(rec._priority_items()[:4], start=1):
                cards.append(
                    """
<div style="border:1px solid #dbe4f0;border-radius:12px;padding:12px;background:#fff;">
  <div style="display:flex;justify-content:space-between;gap:12px;align-items:flex-start;">
    <div>
      <div style="font-weight:700;color:#183153;">%(order)s. %(label)s</div>
      <div style="font-size:12px;color:#526783;margin-top:4px;">%(hint)s</div>
    </div>
    <div style="min-width:42px;height:42px;border-radius:999px;background:#eef5ff;color:#1f4b8f;font-weight:700;display:flex;align-items:center;justify-content:center;">%(count)s</div>
  </div>
</div>
"""
                    % {
                        "order": idx,
                        "label": item["label"],
                        "hint": item["hint"],
                        "count": item["count"],
                    }
                )
            if not cards:
                cards.append(
                    """
<div style="border:1px solid #dbe4f0;border-radius:12px;padding:12px;background:#fff;">
  <div style="font-weight:700;color:#183153;">%(no_blockers)s</div>
  <div style="font-size:12px;color:#526783;margin-top:4px;">%(no_blockers_hint)s</div>
</div>
"""
                    % {
                        "no_blockers": self._cc_t("No critical blockers right now"),
                        "no_blockers_hint": self._cc_t(
                            "Use the Operations and Governance tabs below to continue routine work and preventive follow-up."
                        ),
                    }
                )
            rec.alert_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;">%s</div>' % "".join(cards)

    @api.model
    def _action(self, xmlid):
        return self.env.ref(xmlid).sudo().read()[0]

    def action_open_new_request(self):
        return {
            "type": "ir.actions.act_window",
            "name": self._cc_t("New Test Request"),
            "res_model": "lab.test.request",
            "view_mode": "form",
            "target": "current",
            "context": {"default_request_type": "individual"},
        }

    def action_open_receive_sample_wizard(self):
        return self._action("laboratory_management.action_lab_sample_receive_wizard")

    def action_open_import_results_wizard(self):
        return self._action("laboratory_management.action_lab_result_import_wizard")

    def action_open_instrument_import_wizard(self):
        return self._action("laboratory_management.action_lab_instrument_result_import_wizard")

    def action_open_requests_all(self):
        return self._action("laboratory_management.action_lab_test_request")

    def action_open_requests_draft(self):
        action = self._action("laboratory_management.action_lab_test_request")
        action["domain"] = [("state", "=", "draft")]
        return action

    def action_open_requests_triage(self):
        return self._action("laboratory_management.action_lab_test_request_to_triage")

    def action_open_requests_quote(self):
        return self._action("laboratory_management.action_lab_test_request_to_quote")

    def action_open_requests_approved(self):
        action = self._action("laboratory_management.action_lab_test_request")
        action["domain"] = [("state", "=", "approved")]
        return action

    def action_open_samples_all(self):
        return self._action("laboratory_management.action_lab_sample")

    def action_open_received_samples(self):
        action = self._action("laboratory_management.action_lab_sample")
        action["domain"] = [("state", "=", "received")]
        return action

    def action_open_in_progress_samples(self):
        action = self._action("laboratory_management.action_lab_sample")
        action["domain"] = [("state", "=", "in_progress")]
        return action

    def action_open_overdue_samples(self):
        action = self._action("laboratory_management.action_lab_sample")
        action["domain"] = [("is_overdue", "=", True)]
        return action

    def action_open_analysis_queue(self):
        return self._action("laboratory_management.action_lab_analysis_queue")

    def action_open_samples_to_verify(self):
        return self._action("laboratory_management.action_lab_sample_to_verify")

    def action_open_manual_review(self):
        return self._action("laboratory_management.action_lab_manual_review_queue")

    def action_open_worksheets(self):
        return self._action("laboratory_management.action_lab_worksheet")

    def action_open_dispatch_unacked(self):
        return self._action("laboratory_management.action_lab_report_dispatch_unacked")

    def action_open_qc_runs(self):
        return self._action("laboratory_management.action_lab_qc_run")

    def action_open_release_blockers(self):
        return self._action("laboratory_management.action_lab_release_blocker")

    def action_open_qc_reject_recent(self):
        action = self._action("laboratory_management.action_lab_qc_run")
        action["domain"] = [("status", "=", "reject")]
        return action

    def action_open_task_board(self):
        return self._action("laboratory_management.action_lab_task_board_wizard")

    def action_open_change_control(self):
        return self._action("laboratory_management.action_lab_change_control")

    def action_open_nonconformance(self):
        return self._action("laboratory_management.action_lab_nonconformance")

    def action_open_risk_register(self):
        return self._action("laboratory_management.action_lab_risk_register")

    def action_open_high_risks(self):
        action = self._action("laboratory_management.action_lab_risk_register")
        action["domain"] = [("state", "not in", ("closed", "accepted", "cancel")), ("risk_level", "in", ("high", "critical"))]
        return action

    def action_open_change_ready(self):
        action = self._action("laboratory_management.action_lab_change_control")
        action["domain"] = [("effective_ready", "=", True), ("state", "in", ("approved", "implementation", "validation"))]
        return action

    def action_open_medical_waste(self):
        return self._action("laboratory_management.action_lab_medical_waste_batch")

    def action_open_overdue_waste(self):
        action = self._action("laboratory_management.action_lab_medical_waste_batch")
        action["domain"] = [("is_overdue", "=", True)]
        return action

    def action_open_my_lab_activities(self):
        return {
            "type": "ir.actions.act_window",
            "name": self._cc_t("My Lab Activities"),
            "res_model": "mail.activity",
            "view_mode": "list,form,kanban",
            "target": "current",
            "domain": [("user_id", "=", self.env.user.id), ("res_model", "in", self._lab_activity_models())],
            "context": {"search_default_assigned_to_me": 1},
        }

    def action_open_my_overdue_lab_activities(self):
        return {
            "type": "ir.actions.act_window",
            "name": self._cc_t("My Overdue Lab Activities"),
            "res_model": "mail.activity",
            "view_mode": "list,form,kanban",
            "target": "current",
            "domain": [
                ("user_id", "=", self.env.user.id),
                ("res_model", "in", self._lab_activity_models()),
                ("date_deadline", "<", fields.Date.context_today(self)),
            ],
            "context": {"search_default_assigned_to_me": 1},
        }

    def name_get(self):
        return [(rec.id, self._cc_t("Control Center")) for rec in self]
