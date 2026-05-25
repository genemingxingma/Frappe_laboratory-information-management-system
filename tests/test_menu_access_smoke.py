from odoo.tests.common import TransactionCase


class TestMenuAccessSmoke(TransactionCase):
    def test_visible_laboratory_menu_actions_have_models_and_read_access(self):
        root = self.env.ref("laboratory_management.menu_laboratory_root")
        menus = self.env["ir.ui.menu"].search([("id", "child_of", root.id)])
        no_one_group = self.env.ref("base.group_no_one")
        missing_models = []
        missing_access = []
        action_models = set()

        for menu in menus:
            if not menu.action:
                continue
            action = menu.action
            if action._name != "ir.actions.act_window" or not action.res_model:
                continue
            if no_one_group in menu.groups_id:
                continue
            model_name = action.res_model
            if model_name not in self.env.registry.models:
                missing_models.append("%s -> %s" % (menu.complete_name, model_name))
                continue
            action_models.add(model_name)

        access_obj = self.env["ir.model.access"].sudo()
        for model_name in sorted(action_models):
            has_read_access = bool(
                access_obj.search(
                    [
                        ("model_id.model", "=", model_name),
                        ("perm_read", "=", True),
                    ],
                    limit=1,
                )
            )
            if not has_read_access:
                missing_access.append(model_name)

        self.assertFalse(missing_models, "Menu actions point to missing models:\n%s" % "\n".join(missing_models))
        self.assertFalse(missing_access, "Menu action models have no read access:\n%s" % "\n".join(missing_access))

    def test_control_center_can_compute_for_lab_manager(self):
        base_group = self.env.ref("base.group_user")
        manager_group = self.env.ref("laboratory_management.group_lab_manager")
        manager = self.env["res.users"].create(
            {
                "name": "Menu Smoke Lab Manager",
                "login": "menu_smoke_lab_manager",
                "email": "menu.smoke.manager@example.com",
                "group_ids": [(6, 0, [base_group.id, manager_group.id])],
            }
        )
        wizard = self.env["lab.control.center.wizard"].with_user(manager).create({})
        self.assertEqual(wizard.display_role, "manager")
        self.assertTrue(wizard.flow_html)
        self.assertTrue(wizard.alert_html)
