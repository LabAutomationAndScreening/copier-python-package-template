# ============== WARNING ==============================================================================
# File is managed by copier template: gh:LabAutomationAndScreening/copier-base-template.git
# See .config/.copier-managed-files.json for details.
#
# You are welcome to make changes to this file in your repo if they are custom to your project,
# but if the change should be shared with other projects, please backport it to the template repo.
# =====================================================================================================
# adapted from https://github.com/copier-org/copier-template-extensions#context-hook-extension
from typing import Any
from typing import override

from copier_template_extensions import ContextHook


class ContextUpdater(ContextHook):
    update = False

    @override
    def hook(  # noqa: PLR0915 # yes, this is a lot of statements, but it's all just creating the dict
        self, context: dict[Any, Any]
    ) -> dict[Any, Any]:
        context["uv_version"] = "0.13.10"
        context["pnpm_version"] = "12.9.1"
        context["npm_version"] = "11.13.0"
        context["nvm_version"] = "0.40.5"
        context["pre_commit_version"] = "==4.7.0"
        context["identify_version"] = "==2.6.20"
        context["prek_version"] = "==0.5.12"
        context["task_version"] = "==3.53.1"
        context["biome_version"] = "2.5.15"
        context["pytest_version"] = ">=9.2.0"
        context["pytest_randomly_version"] = ">=5.1.0"
        context["pytest_cov_version"] = ">=7.1.0"
        context["copier_version"] = "==9.19.1"
        context["copier_template_extensions_version"] = "==0.3.4"
        context["sphinx_version"] = "9.0.4"
        context["pulumi_version"] = ">=3.280.0"
        context["pulumi_aws_version"] = ">=7.58.0"
        context["pulumi_aws_native_version"] = ">=1.89.0"
        context["pulumi_command_version"] = ">=1.3.0"
        context["pulumi_github_version"] = ">=6.15.1"
        context["pulumi_okta_version"] = ">=7.1.0"
        context["boto3_version"] = "==1.44.7"
        context["ephemeral_pulumi_deploy_version"] = ">=0.0.10"
        context["pydantic_version"] = ">=2.14.4"
        context["typing_extensions_version"] = ">=4.16.0"
        context["pyinstaller_version"] = ">=6.22.3"
        context["setuptools_version"] = "80.7.1"
        context["strawberry_graphql_version"] = "==0.298.0"
        context["fastapi_version"] = ">=0.165.0"
        context["fastapi_offline_version"] = ">=1.7.7"
        context["starlette_version"] = ">=1.10.0"
        context["uvicorn_version"] = ">=0.55.0"
        context["lab_auto_pulumi_version"] = ">=0.7.0"
        context["ariadne_codegen_version"] = ">=0.18.0"
        context["pytest_mock_version"] = ">=3.17.0"
        context["uuid_utils_version"] = ">=1.3.0"
        context["syrupy_version"] = ">=7.0.3"
        context["structlog_version"] = ">=26.1.0"
        context["httpx_version"] = ">=0.29.0"
        context["httpx2_version"] = ">=2.16.2"
        context["python_kiota_bundle_version"] = ">=1.14.1"
        context["vcrpy_version"] = ">=9.4.2"
        context["pytest_recording_version"] = ">=0.15.0"
        context["pytest_asyncio_version"] = ">=1.5.0"
        context["pytest_timeout_version"] = ">=2.4.0"
        context["pytest_reserial_version"] = ">=0.6.1"
        context["python_faker_version"] = ">=40.63.0"
        context["mutmut_version"] = ">=3.9.0"
        # Pinned exactly so CI runs of the copier templates don't pick up unanticipated pyright releases: projects rendered
        # on the fly in CI have no committed lock file to hold the version still.
        context["pyright_version"] = "==1.1.414"
        context["pyrefly_version"] = "==1.4.0"
        context["vacuum_openapi_version"] = "0.42.3"
        #######
        context["dotnet_sdk_version"] = "10.0.201"

        context["default_node_version"] = "24.22.1"
        context["nuxt_ui_version"] = "^4.10.0"
        context["nuxt_version"] = "^4.4.6"
        context["nuxt_icon_version"] = "^2.2.1"
        context["typescript_version"] = "^6.0.2"
        context["playwright_version"] = "^1.61.1"
        context["vue_version"] = "^3.5.30"
        context["vue_tsc_version"] = "^3.3.2"
        context["vue_devtools_api_version"] = "^8.1.0"
        context["vue_router_version"] = "^5.1.0"
        context["dotenv_cli_version"] = "^11.0.0"
        context["faker_version"] = "^10.5.0"
        context["vitest_version"] = "^4.1.7"
        context["vitest_eslint_plugin_version"] = "^1.6.17"
        context["eslint_version"] = "^10.5.0"
        context["nuxt_eslint_version"] = "^1.16.0"
        context["zod_version"] = "^4.3.6"
        context["zod_from_json_schema_version"] = "^0.5.1"
        context["nuxt_apollo_version"] = "5.0.0-alpha.15"
        context["graphql_codegen_cli_version"] = "^7.1.2"
        context["graphql_tools_mock_version"] = "^9.1.0"
        context["tailwindcss_version"] = "^4.2.0"
        context["iconify_vue_version"] = "^5.0.0"
        context["iconify_json_lucide_version"] = "^1.2.71"
        context["nuxt_fonts_version"] = "^0.14.0"
        context["nuxtjs_color_mode_version"] = "^4.0.0"
        context["vue_test_utils_version"] = "^2.4.6"
        context["nuxt_test_utils_version"] = "^4.0.3"
        context["vue_eslint_parser_version"] = "^10.4.0"
        context["happy_dom_version"] = "^20.10.1"
        context["node_kiota_bundle_version"] = "1.0.0-preview.103"
        context["labsync_nuxt_common_version"] = "^0.2.3"
        context["tanstack_vue_table_version"] = "^8.21.3"
        context["unplugin_auto_import_version"] = "^21.0.0"
        context["openapi_types_version"] = "^12.1.3"

        context["gha_checkout"] = "v7.0.1"
        context["gha_setup_python"] = "v7.1.0"
        context["gha_cache"] = "v6.1.0"
        context["gha_upload_artifact"] = "v7.0.2"
        context["gha_download_artifact"] = "v8.0.2"
        context["gha_github_script"] = "v8.0.0"
        context["gha_setup_buildx"] = "v4.4.1"
        context["buildx_version"] = "v0.37.1"
        context["gha_docker_build_push"] = "v7.4.0"
        context["gha_configure_aws_credentials"] = "v6.3.3"
        context["gha_amazon_ecr_login"] = "v2.2.1"
        context["gha_setup_node"] = "v7.2.0"
        context["gha_pnpm_setup"] = "v2.1.0"
        context["gha_setup_dotnet"] = "v6.1.0"
        context["gha_action_gh_release"] = "v3.1.0"
        context["gha_codecov"] = "v7.1.1"
        context["gha_mutex"] = "1ebad517141198e08d47cf72f3c0975316620a65 # v1.0.0-alpha.10"
        context["gha_paths_filter"] = "ceb8a2b8f2d89434be7ff52d3de7ec3738c5cc9d # v4.0.3"
        context["gha_pypi_publish"] = "v1.14.3"
        context["gha_sleep"] = "v2.0.4"
        context["gha_absaoss_k3d"] = "v2.4.0"
        context["k3d_version"] = "v5.9.0"
        context["gha_azure_setup_helm"] = "v5.1.0"
        context["helm_version"] = "v3.22.1"
        context["helm_unittest_version"] = "v1.2.1"
        context["gha_azure_setup_kubectl"] = "v5.2.0"
        context["kubectl_version"] = "v1.37.0"
        context["gha_linux_runner"] = "ubuntu-24.04"
        context["gha_windows_runner"] = "windows-2025"
        context["gha_short_timeout_minutes"] = "2"
        context["gha_medium_timeout_minutes"] = "8"
        context["gha_long_timeout_minutes"] = "15"
        context["gha_xlong_timeout_minutes"] = "45"
        context["gha_xxlong_timeout_minutes"] = "90"

        context["debian_release_name"] = "trixie"
        context["alpine_image_version"] = "3.24"
        context["nginx_image_version"] = "1.30.9"
        context["uv_image_digest"] = "sha256:a3ea1357342c1a4bf9a0c53a3deb1b55379aefa037338d8113d5771efa01774f"
        context["nginx_image_digest"] = "sha256:2192246648c6f5e77d39051cc572201eca0eb006a4bad0347eeab4768415b682"

        context["beads_version"] = "1.2.2"
        context["dolt_image_version"] = "2.1.0"

        context["kiota_cli_version"] = "1.32.4"

        context["py312_version"] = "3.12.7"
        context["py313_version"] = "3.13.9"
        context["py314_version"] = "3.14.0"

        # Kludge to be able to help symlinked jinja files in the child and grandchild templates
        context["template_uses_vuejs"] = False
        context["template_uses_typescript"] = False
        context["template_uses_python"] = True
        return context
