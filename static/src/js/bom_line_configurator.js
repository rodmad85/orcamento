import { Dialog } from "@web/core/dialog/dialog";
import { VariantMixin } from "@sale/js/variant_mixin";
import { rpc } from "@web/core/network/rpc";
import { Component, onWillStart, onMounted } from "@odoo/owl";
import { registry } from "@web/core/registry";
import "./../xml/bom_line_configurator_dialog.xml";

export class BomLineConfiguratorDialog extends Component {
    static template = "orcamento.BomLineConfiguratorDialog";
    static components = { Dialog };

    setup() {
        this.bomLineId = this.props.bom_line_id;
        this.confirmed = false;
        this.contentHtml = "";

        onWillStart(async () => {
            const html = await rpc("/orcamento/bom_line_configurator/get_html", {
                bom_line_id: this.bomLineId,
            });
            if (html) {
                this.contentHtml = html;
            }
        });

        onMounted(() => {
            this.triggerVariantChange(this.el);
        });
    }

    async _onConfirm() {
        const $container = this.el.querySelector(".js_product") || this.el;
        const ptavIds = this.getSelectedVariantValues($container);

        try {
            await rpc("/orcamento/bom_line_configurator/save", {
                bom_line_id: this.bomLineId,
                ptav_ids: ptavIds,
            });
            this.confirmed = true;
            this.props.close();
            this.env.services.notification.add("Produto configurado com sucesso!", {
                type: "success",
            });
        } catch (error) {
            const msg = error.message || "Erro ao configurar produto.";
            this.env.services.notification.add(msg, {
                type: "danger",
            });
        }
    }
}

export const bomLineConfiguratorAction = (env, action) => {
    const params = action.params || {};
    return new Promise((resolve) => {
        env.services.dialog.add(BomLineConfiguratorDialog, {
            bom_line_id: params.bom_line_id,
            onClose: () => {
                if (params.confirmed && params.bom_id && params.bom_id > 0) {
                    env.services.action.doAction({
                        type: "ir.actions.act_window",
                        res_model: params.bom_model || "mrp.bom",
                        res_id: params.bom_id,
                        views: [[false, "form"]],
                        target: "current",
                        flags: { mode: "edit" },
                    });
                }
                resolve();
            },
        });
    });
};

registry.category("actions").add("orca.bom_line_configurator", bomLineConfiguratorAction);