---
title: "CNCF 全プロジェクト一覧"
---

<!-- このファイルは tools/gen_cncf_list.py が生成します。手で編集せず、スクリプトを再実行してください。 -->

CNCF の公式ページ（[Projects](https://www.cncf.io/projects/)・[Sandbox](https://www.cncf.io/sandbox-projects/)・[Archived](https://www.cncf.io/archived-projects/)）に掲載されている**全プロジェクト**です（確認日 **2026-12-31**）。用途別の整理は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/) にあります。

| 区分 | 件数 |
|---|---|
| Graduated | 41 |
| Incubating | 38 |
| Sandbox | 162 |
| Archived（終了） | 28 |
| 現役の合計（Graduated + Incubating + Sandbox） | 241 |

:::caution[件数と日付の読み方]
- 件数は上記ページに表示されたプロジェクトを**数えた結果**で、ページ自体は合計を表示していません。CNCF の 2026-11-10 の発表は「231 プロジェクト」としており、**数え方や時点の違いで一致しません**（Landscape のデータでも 241 件で、受理日はすべて発表日以前のため、発表後の追加では説明できません。発表は数え方を定義しておらず、原因は特定できていません）。
- 「受理日」は公式ページの「accepted to CNCF on」の表記です。**卒業日・Incubating 昇格日ではなく、CNCF に最初に受理された日**です（Tekton のように、後から移管された場合は移管日と読める表記もあります）。成熟度が変わった日付は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/) の「直近の変化」を参照してください。
- 分類は CNCF のページ上の表記（英語）で、本サイトの用途別分類とは異なります。
:::

## Graduated（41）

| プロジェクト | CNCF の分類 | 受理日 |
|---|---|---|
| [Argo](https://www.cncf.io/projects/argo/) | Continuous Integration & Delivery | 2020-03-26 |
| [Buildpacks](https://www.cncf.io/projects/buildpacks/) | Application Definition & Image Build | 2018-10-03 |
| [cert-manager](https://www.cncf.io/projects/cert-manager/) | Security & Compliance | 2020-11-10 |
| [Cilium](https://www.cncf.io/projects/cilium/) | Cloud Native Network | 2021-10-13 |
| [CloudEvents](https://www.cncf.io/projects/cloudevents/) | Streaming & Messaging | 2018-05-15 |
| [containerd](https://www.cncf.io/projects/containerd/) | Container Runtime | 2017-03-29 |
| [CoreDNS](https://www.cncf.io/projects/coredns/) | Coordination & Service Discovery | 2017-02-27 |
| [CRI-O](https://www.cncf.io/projects/cri-o/) | Container Runtime | 2019-04-08 |
| [Crossplane](https://www.cncf.io/projects/crossplane/) | Scheduling & Orchestration | 2020-06-25 |
| [CubeFS](https://www.cncf.io/projects/cubefs/) | Cloud Native Storage | 2019-12-16 |
| [Dapr](https://www.cncf.io/projects/dapr/) | Application Definition & Image Build | 2021-11-09 |
| [Dragonfly](https://www.cncf.io/projects/dragonfly/) | Container Registry | 2018-11-13 |
| [Envoy](https://www.cncf.io/projects/envoy/) | Service Proxy | 2017-09-13 |
| [etcd](https://www.cncf.io/projects/etcd/) | Coordination & Service Discovery | 2018-12-11 |
| [Falco](https://www.cncf.io/projects/falco/) | Security & Compliance | 2018-10-10 |
| [Fluentd](https://www.cncf.io/projects/fluentd/) | Observability | 2016-11-08 |
| [Flux](https://www.cncf.io/projects/flux/) | Continuous Integration & Delivery | 2019-07-15 |
| [Harbor](https://www.cncf.io/projects/harbor/) | Container Registry | 2018-07-31 |
| [Helm](https://www.cncf.io/projects/helm/) | Application Definition & Image Build | 2018-06-01 |
| [in-toto](https://www.cncf.io/projects/in-toto/) | Security & Compliance | 2019-08-14 |
| [Istio](https://www.cncf.io/projects/istio/) | Service Mesh | 2022-09-30 |
| [Jaeger](https://www.cncf.io/projects/jaeger/) | Observability | 2017-09-13 |
| [Karmada](https://www.cncf.io/projects/karmada/) | Scheduling & Orchestration | 2021-09-14 |
| [KEDA](https://www.cncf.io/projects/keda/) | Scheduling & Orchestration | 2020-03-12 |
| [Knative](https://www.cncf.io/projects/knative/) | Scheduling & Orchestration | 2022-03-02 |
| [KubeEdge](https://www.cncf.io/projects/kubeedge/) | Automation & Configuration | 2019-03-18 |
| [Kubeflow](https://www.cncf.io/projects/kubeflow/) | Scheduling & Orchestration | 2023-07-25 |
| [Kubernetes](https://www.cncf.io/projects/kubernetes/) | Scheduling & Orchestration | 2016-03-10 |
| [KubeVirt](https://www.cncf.io/projects/kubevirt/) | Application Definition & Image Build | 2019-09-06 |
| [Kyverno](https://www.cncf.io/projects/kyverno/) | Security & Compliance | 2020-11-10 |
| [Linkerd](https://www.cncf.io/projects/linkerd/) | Service Mesh | 2017-01-23 |
| [NATS](https://www.cncf.io/projects/nats/) | Streaming & Messaging | 2018-03-15 |
| [Open Policy Agent (OPA)](https://www.cncf.io/projects/open-policy-agent-opa/) | Security & Compliance | 2018-03-29 |
| [OpenTelemetry](https://www.cncf.io/projects/opentelemetry/) | Observability | 2019-05-07 |
| [Prometheus](https://www.cncf.io/projects/prometheus/) | Observability | 2016-05-09 |
| [Rook](https://www.cncf.io/projects/rook/) | Cloud Native Storage | 2018-01-29 |
| [SPIFFE](https://www.cncf.io/projects/spiffe/) | Key Management | 2018-03-29 |
| [SPIRE](https://www.cncf.io/projects/spire/) | Key Management | 2018-03-29 |
| [The Update Framework (TUF)](https://www.cncf.io/projects/the-update-framework-tuf/) | Security & Compliance | 2017-10-24 |
| [TiKV](https://www.cncf.io/projects/tikv/) | Database | 2018-08-28 |
| [Vitess](https://www.cncf.io/projects/vitess/) | Database | 2018-02-05 |

## Incubating（38）

| プロジェクト | CNCF の分類 | 受理日 |
|---|---|---|
| [Artifact Hub](https://www.cncf.io/projects/artifact-hub/) | Application Definition & Image Build | 2020-06-25 |
| [Backstage](https://www.cncf.io/projects/backstage/) | Application Definition & Image Build | 2020-09-08 |
| [Chaos Mesh](https://www.cncf.io/projects/chaosmesh/) | Chaos Engineering | 2020-07-14 |
| [Cloud Custodian](https://www.cncf.io/projects/cloud-custodian/) | Automation & Configuration | 2020-06-25 |
| [CloudNativePG](https://www.cncf.io/projects/cloudnativepg/) | Database | 2025-01-21 |
| [Confidential Containers](https://www.cncf.io/projects/confidential-containers/) | Security & Compliance | 2022-03-08 |
| [Container Network Interface (CNI)](https://www.cncf.io/projects/container-network-interface-cni/) | Cloud Native Network | 2017-05-23 |
| [Contour](https://www.cncf.io/projects/contour/) | Service Proxy | 2020-07-07 |
| [Cortex](https://www.cncf.io/projects/cortex/) | Observability | 2018-09-20 |
| [Emissary-Ingress](https://www.cncf.io/projects/emissary-ingress/) | API Gateway | 2021-04-13 |
| [Flatcar Container Linux](https://www.cncf.io/projects/flatcar-container-linux/) | Certified Kubernetes - Distribution | 2024-08-02 |
| [Fluid](https://www.cncf.io/projects/fluid/) | Scheduling & Orchestration | 2021-04-28 |
| [gRPC](https://www.cncf.io/projects/grpc/) | Remote Procedure Call | 2017-02-16 |
| [HAMi](https://www.cncf.io/projects/hami/) | Scheduling & Orchestration | 2024-08-21 |
| [k8gb](https://www.cncf.io/projects/k8gb/) | Coordination & Service Discovery | 2021-03-30 |
| [Keycloak](https://www.cncf.io/projects/keycloak/) | Security & Compliance | 2023-04-10 |
| [KServe](https://www.cncf.io/projects/kserve/) | Framework | 2025-09-29 |
| [Kubescape](https://www.cncf.io/projects/kubescape/) | Security & Compliance | 2022-12-13 |
| [KubeVela](https://www.cncf.io/projects/kubevela/) | Application Definition & Image Build | 2021-06-22 |
| [Lima](https://www.cncf.io/projects/lima/) | Container Runtime | 2022-09-14 |
| [Litmus](https://www.cncf.io/projects/litmus/) | Chaos Engineering | 2020-06-25 |
| [Longhorn](https://www.cncf.io/projects/longhorn/) | Cloud Native Storage | 2019-10-11 |
| [Meshery](https://www.cncf.io/projects/meshery/) | Automation & Configuration | 2021-06-22 |
| [metal3-io](https://www.cncf.io/projects/metal3-io/) | Automation & Configuration | 2020-09-08 |
| [Microcks](https://www.cncf.io/projects/microcks/) | Application Definition & Image Build | 2023-06-22 |
| [Notary Project](https://www.cncf.io/projects/notary-project/) | Security & Compliance | 2017-10-24 |
| [Open Cluster Management](https://www.cncf.io/projects/open-cluster-management/) | Scheduling & Orchestration | 2021-11-09 |
| [OpenCost](https://www.cncf.io/projects/opencost/) | Continuous Optimization | 2022-06-17 |
| [OpenFeature](https://www.cncf.io/projects/openfeature/) | Feature Flagging | 2022-06-17 |
| [OpenFGA](https://www.cncf.io/projects/openfga/) | Security & Compliance | 2022-09-14 |
| [OpenKruise](https://www.cncf.io/projects/openkruise/) | Continuous Integration & Delivery | 2020-11-10 |
| [OpenYurt](https://www.cncf.io/projects/openyurt/) | Automation & Configuration | 2020-09-08 |
| [Operator Framework](https://www.cncf.io/projects/operator-framework/) | Application Definition & Image Build | 2020-07-09 |
| [Strimzi](https://www.cncf.io/projects/strimzi/) | Streaming & Messaging | 2019-08-28 |
| [Tekton](https://www.cncf.io/projects/tekton/) | Continuous Integration & Delivery | 2026-03-13 |
| [Thanos](https://www.cncf.io/projects/thanos/) | Observability | 2019-07-14 |
| [Volcano](https://www.cncf.io/projects/volcano/) | Scheduling & Orchestration | 2020-04-09 |
| [wasmCloud](https://www.cncf.io/projects/wasmcloud/) | Scheduling & Orchestration | 2021-07-13 |

## Sandbox（162、受理日の新しい順）

| プロジェクト | CNCF の分類 | 受理日 |
|---|---|---|
| [VMAPI](https://www.cncf.io/projects/vmapi/) | Application Definition & Image Build | 2026-10-28 |
| [Praxis](https://www.cncf.io/projects/praxis/) | Service Proxy | 2026-09-29 |
| [Hive Commons](https://www.cncf.io/projects/hive-commons/) | Workflow Orchestration | 2026-09-29 |
| [agentregistry](https://www.cncf.io/projects/agentregistry/) | Application Definition & Image Build | 2026-09-29 |
| [OpenRL](https://www.cncf.io/projects/openrl/) | Post Training | 2026-09-28 |
| [MatrixHub](https://www.cncf.io/projects/matrixhub/) | Model Asset and Registry | 2026-09-28 |
| [KubeRay](https://www.cncf.io/projects/kuberay/) | Orchestration and Scheduling | 2026-09-28 |
| [K2s](https://www.cncf.io/projects/k2s/) | Scheduling & Orchestration | 2026-09-28 |
| [gVisor](https://www.cncf.io/projects/gvisor/) | Container Runtime | 2026-09-28 |
| [CAIPE](https://www.cncf.io/projects/caipe/) | Automation & Configuration | 2026-09-28 |
| [AI Runway](https://www.cncf.io/projects/ai-runway/) | Framework | 2026-09-28 |
| [Agent Substrate](https://www.cncf.io/projects/agent-substrate/) | Scheduling & Orchestration | 2026-09-28 |
| [OpenShell](https://www.cncf.io/projects/openshell/) | Security & Compliance | 2026-09-26 |
| [OpenEverest](https://www.cncf.io/projects/openeverest/) | Database | 2026-03-15 |
| [Higress](https://www.cncf.io/projects/higress/) | API Gateway | 2026-03-15 |
| [SDC](https://www.cncf.io/projects/sdc/) | Automation & Configuration | 2026-03-12 |
| [NMstate](https://www.cncf.io/projects/nmstate/) | Automation & Configuration | 2026-03-12 |
| [llm-d](https://www.cncf.io/projects/llm-d/) | Framework | 2026-03-12 |
| [kbind](https://www.cncf.io/projects/kbind/) | Automation & Configuration | 2026-03-12 |
| [Apicurio Registry](https://www.cncf.io/projects/apicurio-registry/) | Streaming & Messaging | 2026-03-12 |
| [Velero](https://www.cncf.io/projects/velero/) | Cloud Native Storage | 2026-03-11 |
| [OpenRiti (formerly OpenChoreo)](https://www.cncf.io/projects/openriti-formerly-openchoreo/) | Continuous Integration & Delivery | 2026-01-06 |
| [Curvine](https://www.cncf.io/projects/curvine/) | Cloud Native Storage | 2026-01-06 |
| [KubeElasti](https://www.cncf.io/projects/kubeelasti/) | Installable Platform | 2026-01-03 |
| [KAI Scheduler](https://www.cncf.io/projects/kai-scheduler/) | Scheduling & Orchestration | 2025-12-21 |
| [Agones](https://www.cncf.io/projects/agones/) | Scheduling & Orchestration | 2025-12-21 |
| [CoHDI](https://www.cncf.io/projects/cohdi/) | Scheduling & Orchestration | 2025-12-19 |
| [HolmesGPT](https://www.cncf.io/projects/holmesgpt/) | Observability | 2025-10-08 |
| [Dalec](https://www.cncf.io/projects/dalec/) | Application Definition & Image Build | 2025-10-08 |
| [Cedar](https://www.cncf.io/projects/cedar/) | Security & Compliance | 2025-10-08 |
| [Oxia](https://www.cncf.io/projects/oxia/) | Coordination & Service Discovery | 2025-10-06 |
| [OAuth2 Proxy](https://www.cncf.io/projects/oauth2-proxy/) | Security & Compliance | 2025-10-02 |
| [xRegistry](https://www.cncf.io/projects/xregistry/) | Application Definition & Image Build | 2025-06-05 |
| [urunc](https://www.cncf.io/projects/urunc/) | Container Runtime | 2025-05-22 |
| [kagent](https://www.cncf.io/projects/kagent/) | Automation & Configuration | 2025-05-22 |
| [Cadence Workflow](https://www.cncf.io/projects/cadence-workflow/) | Automation & Configuration | 2025-05-22 |
| [ModelPack](https://www.cncf.io/projects/modelpack/) | Application Definition & Image Build | 2025-05-13 |
| [OpenTofu](https://www.cncf.io/projects/opentofu/) | Automation & Configuration | 2025-04-23 |
| [KitOps](https://www.cncf.io/projects/kitops/) | Automation & Configuration | 2025-03-04 |
| [Kgateway](https://www.cncf.io/projects/kgateway/) | API Gateway | 2025-03-04 |
| [Interlink](https://www.cncf.io/projects/interlink/) | Container Runtime | 2025-03-04 |
| [Hyperlight](https://www.cncf.io/projects/hyperlight/) | Container Runtime | 2025-03-04 |
| [Cozystack](https://www.cncf.io/projects/cozystack/) | Scheduling & Orchestration | 2025-03-04 |
| [Tokenetes](https://www.cncf.io/projects/tokenetes/) | Security & Compliance | 2025-01-21 |
| [SpinKube](https://www.cncf.io/projects/spinkube/) | Orchestration & Management | 2025-01-21 |
| [Spin](https://www.cncf.io/projects/spin/) | Application Frameworks | 2025-01-21 |
| [SlimFaaS](https://www.cncf.io/projects/slimfaas/) | Installable Platform | 2025-01-21 |
| [Runme Notebooks](https://www.cncf.io/projects/runme-notebooks/) | Automation & Configuration | 2025-01-21 |
| [Podman Desktop](https://www.cncf.io/projects/podman-desktop/) | Application Definition & Image Build | 2025-01-21 |
| [Podman Container Tools](https://www.cncf.io/projects/podman-container-tools/) | Container Runtime | 2025-01-21 |
| [KubeFleet](https://www.cncf.io/projects/kubefleet/) | Scheduling & Orchestration | 2025-01-21 |
| [Drasi](https://www.cncf.io/projects/drasi/) | Streaming & Messaging | 2025-01-21 |
| [container2wasm](https://www.cncf.io/projects/container2wasm/) | Orchestration & Management | 2025-01-21 |
| [composefs](https://www.cncf.io/projects/composefs/) | Container Runtime | 2025-01-21 |
| [bootc](https://www.cncf.io/projects/bootc/) | Container Runtime | 2025-01-21 |
| [k0s](https://www.cncf.io/projects/k0s/) | Scheduling & Orchestration | 2025-01-19 |
| [youki](https://www.cncf.io/projects/youki/) | Container Runtime | 2024-10-17 |
| [OVN-Kubernetes](https://www.cncf.io/projects/ovn-kubernetes/) | Cloud Native Network | 2024-10-17 |
| [Kmesh](https://www.cncf.io/projects/kmesh/) | Service Mesh | 2024-10-17 |
| [KAITO](https://www.cncf.io/projects/kaito/) | Framework | 2024-10-17 |
| [OpenEBS](https://www.cncf.io/projects/openebs/) | Cloud Native Storage | 2024-10-10 |
| [Sermant](https://www.cncf.io/projects/sermant/) | Service Mesh | 2024-10-09 |
| [KusionStack](https://www.cncf.io/projects/kusionstack/) | Automation & Configuration | 2024-09-12 |
| [Ratify](https://www.cncf.io/projects/ratify/) | Security & Compliance | 2024-08-30 |
| [LoxiLB](https://www.cncf.io/projects/loxilb/) | Service Proxy | 2024-08-30 |
| [Perses](https://www.cncf.io/projects/perses/) | Observability | 2024-08-29 |
| [Cartography](https://www.cncf.io/projects/cartography/) | Security & Compliance | 2024-08-23 |
| [Shipwright](https://www.cncf.io/projects/shipwright/) | Application Definition & Image Build | 2024-08-19 |
| [openGemini](https://www.cncf.io/projects/opengemini/) | Database | 2024-07-09 |
| [Score](https://www.cncf.io/projects/score/) | Application Definition & Image Build | 2024-07-08 |
| [OSCAL-COMPASS](https://www.cncf.io/projects/oscal-compass/) | Security & Compliance | 2024-06-21 |
| [Stacker](https://www.cncf.io/projects/stacker/) | Application Definition & Image Build | 2024-06-19 |
| [Kuadrant](https://www.cncf.io/projects/kuadrant/) | API Gateway | 2024-06-19 |
| [bpfman](https://www.cncf.io/projects/bpfman/) | Security & Compliance | 2024-06-19 |
| [Bank-Vaults](https://www.cncf.io/projects/bank-vaults/) | Security & Compliance | 2024-06-18 |
| [Atlantis](https://www.cncf.io/projects/atlantis/) | Automation & Configuration | 2024-06-18 |
| [Radius](https://www.cncf.io/projects/radius/) | Application Definition & Image Build | 2024-04-16 |
| [KubeSlice](https://www.cncf.io/projects/kubeslice/) | Scheduling & Orchestration | 2024-04-16 |
| [Kubean](https://www.cncf.io/projects/kubean/) | Automation & Configuration | 2024-04-16 |
| [Koordinator](https://www.cncf.io/projects/koordinator/) | Scheduling & Orchestration | 2024-04-16 |
| [Kairos](https://www.cncf.io/projects/kairos/) | Automation & Configuration | 2024-04-13 |
| [Connect RPC](https://www.cncf.io/projects/connect-rpc/) | Remote Procedure Call | 2024-04-13 |
| [Spiderpool](https://www.cncf.io/projects/spiderpool/) | Cloud Native Network | 2023-12-19 |
| [KubeStellar](https://www.cncf.io/projects/kubestellar/) | Scheduling & Orchestration | 2023-12-19 |
| [Kuasar](https://www.cncf.io/projects/kuasar/) | Container Runtime | 2023-12-19 |
| [Krkn](https://www.cncf.io/projects/krkn/) | Chaos Engineering | 2023-12-19 |
| [K8sGPT](https://www.cncf.io/projects/k8sgpt/) | Observability | 2023-12-19 |
| [Easegress](https://www.cncf.io/projects/easegress/) | API Gateway | 2023-12-19 |
| [Kube-burner](https://www.cncf.io/projects/kube-burner/) | Continuous Integration & Delivery | 2023-12-18 |
| [KCL](https://www.cncf.io/projects/kcl/) | Automation & Configuration | 2023-09-20 |
| [Kanister](https://www.cncf.io/projects/kanister/) | Cloud Native Storage | 2023-09-20 |
| [Logging Operator (Kube Logging)](https://www.cncf.io/projects/logging-operator-kube-logging/) | Observability | 2023-09-19 |
| [kcp](https://www.cncf.io/projects/kcp/) | Scheduling & Orchestration | 2023-09-19 |
| [Copa](https://www.cncf.io/projects/copa/) | Security & Compliance | 2023-09-19 |
| [KubeClipper](https://www.cncf.io/projects/kubeclipper/) | Certified Kubernetes - Installer | 2023-06-30 |
| [kpt](https://www.cncf.io/projects/kpt/) | Automation & Configuration | 2023-06-30 |
| [Eraser](https://www.cncf.io/projects/eraser/) | Scheduling & Orchestration | 2023-06-30 |
| [HwameiStor](https://www.cncf.io/projects/hwameistor/) | Cloud Native Storage | 2023-06-22 |
| [SOPS](https://www.cncf.io/projects/sops/) | Security & Compliance | 2023-05-17 |
| [SlimToolkit](https://www.cncf.io/projects/slimtoolkit/) | Security & Compliance | 2023-05-17 |
| [PipeCD](https://www.cncf.io/projects/pipecd/) | Continuous Integration & Delivery | 2023-05-17 |
| [Kepler](https://www.cncf.io/projects/kepler/) | Observability | 2023-05-17 |
| [Headlamp](https://www.cncf.io/projects/headlamp/) | Observability | 2023-05-17 |
| [Inspektor Gadget](https://www.cncf.io/projects/inspektor-gadget/) | Observability | 2023-03-07 |
| [Clusternet](https://www.cncf.io/projects/clusternet/) | Scheduling & Orchestration | 2023-03-07 |
| [Paralus](https://www.cncf.io/projects/paralus/) | Security & Compliance | 2022-12-14 |
| [ko](https://www.cncf.io/projects/ko/) | Application Definition & Image Build | 2022-12-14 |
| [Carina](https://www.cncf.io/projects/carina/) | Cloud Native Storage | 2022-12-14 |
| [zot](https://www.cncf.io/projects/zot/) | Container Registry | 2022-12-13 |
| [werf](https://www.cncf.io/projects/werf/) | Continuous Integration & Delivery | 2022-12-13 |
| [Open Policy Containers](https://www.cncf.io/projects/open-policy-containers/) | Security & Compliance | 2022-12-13 |
| [DevSpace](https://www.cncf.io/projects/devspace/) | Application Definition & Image Build | 2022-12-13 |
| [Capsule](https://www.cncf.io/projects/capsule/) | Scheduling & Orchestration | 2022-12-13 |
| [Serverless Devs](https://www.cncf.io/projects/serverless-devs/) | Scheduling & Orchestration | 2022-09-14 |
| [Kured](https://www.cncf.io/projects/kured/) | Scheduling & Orchestration | 2022-09-14 |
| [ContainerSSH](https://www.cncf.io/projects/containerssh/) | Security & Compliance | 2022-09-14 |
| [Carvel](https://www.cncf.io/projects/carvel/) | Application Definition & Image Build | 2022-09-14 |
| [Konveyor](https://www.cncf.io/projects/konveyor/) | Application Definition & Image Build | 2022-07-26 |
| [external-secrets](https://www.cncf.io/projects/external-secrets/) | Security & Compliance | 2022-07-26 |
| [Armada](https://www.cncf.io/projects/armada/) | Scheduling & Orchestration | 2022-07-25 |
| [Kubewarden](https://www.cncf.io/projects/kubewarden/) | Security & Compliance | 2022-06-17 |
| [Clusterpedia](https://www.cncf.io/projects/clusterpedia/) | Scheduling & Orchestration | 2022-06-17 |
| [Aeraki Mesh](https://www.cncf.io/projects/aeraki-mesh/) | Service Mesh | 2022-06-17 |
| [OpenFunction](https://www.cncf.io/projects/openfunction/) | Scheduling & Orchestration | 2022-04-26 |
| [Devfile](https://www.cncf.io/projects/devfile/) | Application Definition & Image Build | 2022-01-11 |
| [KubeArmor](https://www.cncf.io/projects/kubearmor/) | Security & Compliance | 2021-11-16 |
| [kube-rs](https://www.cncf.io/projects/kube-rs/) | Scheduling & Orchestration | 2021-11-16 |
| [K8up](https://www.cncf.io/projects/k8up/) | Cloud Native Storage | 2021-11-16 |
| [Visual Studio Code Kubernetes Tools](https://www.cncf.io/projects/visual-studio-code-kubernetes-tools/) | Application Definition & Image Build | 2021-11-09 |
| [MetalLB](https://www.cncf.io/projects/metallb/) | Service Proxy | 2021-09-14 |
| [Inclavare Containers](https://www.cncf.io/projects/inclavare-containers/) | Container Runtime | 2021-09-14 |
| [Akri](https://www.cncf.io/projects/akri/) | Automation & Configuration | 2021-09-14 |
| [ORAS](https://www.cncf.io/projects/oras/) | Application Definition & Image Build | 2021-07-13 |
| [kube-vip](https://www.cncf.io/projects/kube-vip/) | Cloud Native Network | 2021-06-26 |
| [Pixie](https://www.cncf.io/projects/pixie/) | Observability | 2021-06-22 |
| [WasmEdge Runtime](https://www.cncf.io/projects/wasmedge-runtime/) | Container Runtime | 2021-04-28 |
| [Submariner](https://www.cncf.io/projects/submariner/) | Cloud Native Network | 2021-04-28 |
| [Chaosblade](https://www.cncf.io/projects/chaosblade/) | Chaos Engineering | 2021-04-28 |
| [Antrea](https://www.cncf.io/projects/antrea/) | Cloud Native Network | 2021-04-28 |
| [Trickster](https://www.cncf.io/projects/trickster/) | Observability | 2021-03-30 |
| [Kuberhealthy](https://www.cncf.io/projects/kuberhealthy/) | Observability | 2021-03-30 |
| [Piraeus Datastore](https://www.cncf.io/projects/piraeus-datastore/) | Cloud Native Storage | 2021-01-26 |
| [OpenGitOps](https://www.cncf.io/projects/opengitops/) | Continuous Integration & Delivery | 2021-01-26 |
| [Kube-OVN](https://www.cncf.io/projects/kube-ovn/) | Cloud Native Network | 2021-01-26 |
| [Distribution](https://www.cncf.io/projects/distribution/) | Container Registry | 2021-01-26 |
| [Athenz](https://www.cncf.io/projects/athenz/) | Key Management | 2021-01-26 |
| [Tinkerbell](https://www.cncf.io/projects/tinkerbell/) | Automation & Configuration | 2020-11-10 |
| [SchemaHero](https://www.cncf.io/projects/schemahero/) | Database | 2020-11-10 |
| [CDK for Kubernetes (CDK8s)](https://www.cncf.io/projects/cdk-for-kubernetes-cdk8s/) | Automation & Configuration | 2020-11-10 |
| [Keylime](https://www.cncf.io/projects/keylime/) | Security & Compliance | 2020-09-22 |
| [Tremor](https://www.cncf.io/projects/tremor/) | Streaming & Messaging | 2020-09-08 |
| [Porter](https://www.cncf.io/projects/porter/) | Application Definition & Image Build | 2020-09-08 |
| [k3s](https://www.cncf.io/projects/k3s/) | Certified Kubernetes - Distribution | 2020-08-19 |
| [Open Workflow Specification](https://www.cncf.io/projects/open-workflow-specification/) | Application Definition & Image Build | 2020-07-14 |
| [Parsec](https://www.cncf.io/projects/parsec/) | Security & Compliance | 2020-06-25 |
| [Kuma](https://www.cncf.io/projects/kuma/) | Service Mesh | 2020-06-25 |
| [KUDO](https://www.cncf.io/projects/kudo/) | Application Definition & Image Build | 2020-06-25 |
| [Dex](https://www.cncf.io/projects/dex/) | Security & Compliance | 2020-06-25 |
| [BFE](https://www.cncf.io/projects/bfe/) | Service Proxy | 2020-06-25 |
| [Network Service Mesh](https://www.cncf.io/projects/network-service-mesh/) | Cloud Native Network | 2019-04-11 |
| [Virtual Kubelet](https://www.cncf.io/projects/virtual-kubelet/) | Container Runtime | 2018-12-04 |
| [Telepresence](https://www.cncf.io/projects/telepresence/) | Application Definition & Image Build | 2018-05-15 |

## Archived（28）

CNCF のプロジェクトとしては終了したものです。受理日は終了日ではありません。

| プロジェクト | CNCF の分類 | 受理日 |
|---|---|---|
| [Brigade](https://www.cncf.io/projects/brigade/) | Continuous Integration & Delivery | 2019-03-18 |
| [CNI-Genie](https://www.cncf.io/projects/cni-genie/) | Cloud Native Network | 2020-06-25 |
| [Curiefense](https://www.cncf.io/projects/curiefense/) | Security & Compliance | 2021-01-26 |
| [Curve](https://www.cncf.io/projects/curve/) | Cloud Native Storage | 2022-06-17 |
| [DevStream](https://www.cncf.io/projects/devstream/) | Automation & Configuration | 2022-06-17 |
| [FabEdge](https://www.cncf.io/projects/fabedge/) | Cloud Native Network | 2022-03-08 |
| [Fonio](https://www.cncf.io/projects/fonio/) | Observability | 2021-03-30 |
| [Hexa](https://www.cncf.io/projects/hexa/) | Security & Compliance | 2022-07-26 |
| [Keptn](https://www.cncf.io/projects/keptn/) | Continuous Integration & Delivery | 2020-06-25 |
| [Krator](https://www.cncf.io/projects/krator/) | Application Definition & Image Build | 2021-07-13 |
| [Krustlet](https://www.cncf.io/projects/krustlet/) | Container Runtime | 2021-07-13 |
| [KubeDL](https://www.cncf.io/projects/kubedl/) | Automation & Configuration | 2021-06-22 |
| [Merbridge](https://www.cncf.io/projects/merbridge/) | Service Mesh | 2022-12-14 |
| [Nocalhost](https://www.cncf.io/projects/nocalhost/) | Application Definition & Image Build | 2021-11-16 |
| [Open Service Mesh](https://www.cncf.io/projects/open-service-mesh/) | Service Mesh | 2020-09-08 |
| [OpenELB](https://www.cncf.io/projects/openelb/) | Service Proxy | 2021-11-09 |
| [OpenMetrics](https://www.cncf.io/projects/openmetrics/) | Observability | 2018-08-10 |
| [OpenTracing](https://www.cncf.io/projects/opentracing/) | Observability | 2016-10-11 |
| [Pravega](https://www.cncf.io/projects/pravega/) | Streaming & Messaging | 2020-11-10 |
| [rkt](https://www.cncf.io/projects/rkt/) | Container Runtime | 2017-03-29 |
| [sealer](https://www.cncf.io/projects/sealer/) | Application Definition & Image Build | 2022-04-26 |
| [Service Mesh Interface (SMI)](https://www.cncf.io/projects/service-mesh-interface-smi/) | Service Mesh | 2020-03-19 |
| [Service Mesh Performance](https://www.cncf.io/projects/service-mesh-performance/) | Service Mesh | 2021-06-22 |
| [Skooner](https://www.cncf.io/projects/skooner/) | Observability | 2021-01-26 |
| [SuperEdge](https://www.cncf.io/projects/superedge/) | Automation & Configuration | 2021-09-14 |
| [Teller](https://www.cncf.io/projects/teller/) | Key Management | 2022-04-26 |
| [Vineyard](https://www.cncf.io/projects/vineyard/) | Cloud Native Storage | 2021-04-28 |
| [Xline](https://www.cncf.io/projects/xline/) | Coordination & Service Discovery | 2023-06-30 |
