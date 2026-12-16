# Resumo dos resultados (gerado por scripts/make_figures.py)

- Componentes no lockfile (verdade de referência): 111
- CycloneDX e SPDX com os mesmos componentes em todos os casos: sim

- Achados idênticos entre CycloneDX e SPDX para todo scanner/gerador/cenário: sim

| cenário | scanner | entrada | achados | VP | FP | FN | rev. | t_var | t_total | extra |
|---|---|---|---|---|---|---|---|---|---|---|
| S1-lockfile | grype | direto | 9 | 9 | 0 | 0 | 1.0 | 2.73 | 2.73 | 0.0 |
| S1-lockfile | grype | syft-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 2.735 | 3.708 | 0.978 |
| S1-lockfile | grype | syft-spdx | 9 | 9 | 0 | 0 | 1.0 | 2.681 | 3.704 | 0.974 |
| S1-lockfile | grype | syft-img-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 2.662 | 3.596 | 0.866 |
| S1-lockfile | grype | syft-img-spdx | 0 | 0 | 0 | 9 | 0.0 | 2.631 | 3.57 | 0.84 |
| S1-lockfile | grype | trivy-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 2.714 | 2.842 | 0.112 |
| S1-lockfile | grype | trivy-spdx | 9 | 9 | 0 | 0 | 1.0 | 2.746 | 2.873 | 0.143 |
| S1-lockfile | grype | trivy-rootfs-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 2.591 | 2.714 | -0.016 |
| S1-lockfile | grype | trivy-rootfs-spdx | 0 | 0 | 0 | 9 | 0.0 | 2.591 | 2.712 | -0.018 |
| S1-lockfile | trivy | direto | 10 | 9 | 1 | 0 | 1.0 | 0.13 | 0.13 | 0.0 |
| S1-lockfile | trivy | syft-cyclonedx | 10 | 9 | 1 | 0 | 1.0 | 0.127 | 1.1 | 0.97 |
| S1-lockfile | trivy | syft-spdx | 10 | 9 | 1 | 0 | 1.0 | 0.133 | 1.156 | 1.026 |
| S1-lockfile | trivy | syft-img-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.121 | 1.054 | 0.925 |
| S1-lockfile | trivy | syft-img-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.119 | 1.058 | 0.928 |
| S1-lockfile | trivy | trivy-cyclonedx | 10 | 9 | 1 | 0 | 1.0 | 0.127 | 0.255 | 0.126 |
| S1-lockfile | trivy | trivy-spdx | 10 | 9 | 1 | 0 | 1.0 | 0.13 | 0.257 | 0.127 |
| S1-lockfile | trivy | trivy-rootfs-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.12 | 0.243 | 0.113 |
| S1-lockfile | trivy | trivy-rootfs-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.117 | 0.237 | 0.107 |
| S1-lockfile | osv-scanner | direto | 9 | 9 | 0 | 0 | 1.0 | 11.455 | 11.455 | 0.0 |
| S1-lockfile | osv-scanner | syft-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 11.433 | 12.406 | 0.951 |
| S1-lockfile | osv-scanner | syft-spdx | 9 | 9 | 0 | 0 | 1.0 | 11.38 | 12.403 | 0.947 |
| S1-lockfile | osv-scanner | syft-img-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 11.091 | 12.024 | 0.569 |
| S1-lockfile | osv-scanner | syft-img-spdx | 0 | 0 | 0 | 9 | 0.0 | 11.146 | 12.084 | 0.629 |
| S1-lockfile | osv-scanner | trivy-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 11.374 | 11.502 | 0.047 |
| S1-lockfile | osv-scanner | trivy-spdx | 9 | 9 | 0 | 0 | 1.0 | 11.429 | 11.555 | 0.1 |
| S1-lockfile | osv-scanner | trivy-rootfs-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 11.099 | 11.222 | -0.233 |
| S1-lockfile | osv-scanner | trivy-rootfs-spdx | 0 | 0 | 0 | 9 | 0.0 | 11.096 | 11.217 | -0.239 |
| S2-instalado | grype | direto | 9 | 9 | 0 | 0 | 1.0 | 2.997 | 2.997 | 0.0 |
| S2-instalado | grype | syft-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 2.879 | 4.406 | 1.41 |
| S2-instalado | grype | syft-spdx | 9 | 9 | 0 | 0 | 1.0 | 2.918 | 4.432 | 1.436 |
| S2-instalado | grype | syft-img-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 2.872 | 4.378 | 1.381 |
| S2-instalado | grype | syft-img-spdx | 9 | 9 | 0 | 0 | 1.0 | 2.677 | 4.194 | 1.197 |
| S2-instalado | grype | trivy-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 2.765 | 2.98 | -0.017 |
| S2-instalado | grype | trivy-spdx | 9 | 9 | 0 | 0 | 1.0 | 2.765 | 2.982 | -0.015 |
| S2-instalado | grype | trivy-rootfs-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 2.66 | 2.848 | -0.149 |
| S2-instalado | grype | trivy-rootfs-spdx | 9 | 9 | 0 | 0 | 1.0 | 2.658 | 2.85 | -0.147 |
| S2-instalado | trivy | direto | 10 | 9 | 1 | 0 | 1.0 | 0.223 | 0.223 | 0.0 |
| S2-instalado | trivy | syft-cyclonedx | 10 | 9 | 1 | 0 | 1.0 | 0.126 | 1.654 | 1.43 |
| S2-instalado | trivy | syft-spdx | 10 | 9 | 1 | 0 | 1.0 | 0.138 | 1.653 | 1.43 |
| S2-instalado | trivy | syft-img-cyclonedx | 10 | 9 | 1 | 0 | 1.0 | 0.127 | 1.632 | 1.409 |
| S2-instalado | trivy | syft-img-spdx | 10 | 9 | 1 | 0 | 1.0 | 0.139 | 1.656 | 1.433 |
| S2-instalado | trivy | trivy-cyclonedx | 10 | 9 | 1 | 0 | 1.0 | 0.124 | 0.339 | 0.116 |
| S2-instalado | trivy | trivy-spdx | 10 | 9 | 1 | 0 | 1.0 | 0.131 | 0.347 | 0.124 |
| S2-instalado | trivy | trivy-rootfs-cyclonedx | 10 | 9 | 1 | 0 | 1.0 | 0.126 | 0.314 | 0.091 |
| S2-instalado | trivy | trivy-rootfs-spdx | 10 | 9 | 1 | 0 | 1.0 | 0.137 | 0.329 | 0.105 |
| S2-instalado | osv-scanner | direto | 9 | 9 | 0 | 0 | 1.0 | 11.796 | 11.796 | 0.0 |
| S2-instalado | osv-scanner | syft-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 11.61 | 13.138 | 1.342 |
| S2-instalado | osv-scanner | syft-spdx | 9 | 9 | 0 | 0 | 1.0 | 11.58 | 13.095 | 1.299 |
| S2-instalado | osv-scanner | syft-img-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 11.587 | 13.093 | 1.297 |
| S2-instalado | osv-scanner | syft-img-spdx | 9 | 9 | 0 | 0 | 1.0 | 11.688 | 13.205 | 1.409 |
| S2-instalado | osv-scanner | trivy-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 11.535 | 11.75 | -0.046 |
| S2-instalado | osv-scanner | trivy-spdx | 9 | 9 | 0 | 0 | 1.0 | 11.546 | 11.762 | -0.034 |
| S2-instalado | osv-scanner | trivy-rootfs-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 11.473 | 11.661 | -0.135 |
| S2-instalado | osv-scanner | trivy-rootfs-spdx | 9 | 9 | 0 | 0 | 1.0 | 12.027 | 12.219 | 0.423 |
| S3-manifesto | grype | direto | 0 | 0 | 0 | 9 | 0.0 | 3.166 | 3.166 | 0.0 |
| S3-manifesto | grype | syft-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 3.282 | 4.364 | 1.198 |
| S3-manifesto | grype | syft-spdx | 0 | 0 | 0 | 9 | 0.0 | 3.283 | 4.388 | 1.222 |
| S3-manifesto | grype | syft-img-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 2.985 | 4.2 | 1.035 |
| S3-manifesto | grype | syft-img-spdx | 0 | 0 | 0 | 9 | 0.0 | 2.968 | 4.184 | 1.018 |
| S3-manifesto | grype | trivy-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 3.021 | 3.179 | 0.014 |
| S3-manifesto | grype | trivy-spdx | 0 | 0 | 0 | 9 | 0.0 | 2.964 | 3.095 | -0.071 |
| S3-manifesto | grype | trivy-rootfs-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 2.971 | 3.108 | -0.058 |
| S3-manifesto | grype | trivy-rootfs-spdx | 0 | 0 | 0 | 9 | 0.0 | 2.983 | 3.119 | -0.046 |
| S3-manifesto | trivy | direto | 0 | 0 | 0 | 9 | 0.0 | 0.135 | 0.135 | 0.0 |
| S3-manifesto | trivy | syft-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.129 | 1.211 | 1.077 |
| S3-manifesto | trivy | syft-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.124 | 1.229 | 1.094 |
| S3-manifesto | trivy | syft-img-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.13 | 1.345 | 1.211 |
| S3-manifesto | trivy | syft-img-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.126 | 1.342 | 1.207 |
| S3-manifesto | trivy | trivy-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.125 | 0.284 | 0.149 |
| S3-manifesto | trivy | trivy-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.126 | 0.258 | 0.123 |
| S3-manifesto | trivy | trivy-rootfs-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.129 | 0.266 | 0.131 |
| S3-manifesto | trivy | trivy-rootfs-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.128 | 0.264 | 0.129 |
| S3-manifesto | osv-scanner | direto | 0 | 0 | 0 | 9 | 0.0 | 0.108 | 0.108 | 0.0 |
| S3-manifesto | osv-scanner | syft-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.106 | 1.188 | 1.08 |
| S3-manifesto | osv-scanner | syft-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.107 | 1.213 | 1.104 |
| S3-manifesto | osv-scanner | syft-img-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 12.462 | 13.677 | 13.569 |
| S3-manifesto | osv-scanner | syft-img-spdx | 0 | 0 | 0 | 9 | 0.0 | 12.178 | 13.394 | 13.285 |
| S3-manifesto | osv-scanner | trivy-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.123 | 0.282 | 0.174 |
| S3-manifesto | osv-scanner | trivy-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.122 | 0.253 | 0.145 |
| S3-manifesto | osv-scanner | trivy-rootfs-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 12.663 | 12.801 | 12.692 |
| S3-manifesto | osv-scanner | trivy-rootfs-spdx | 0 | 0 | 0 | 9 | 0.0 | 12.589 | 12.725 | 12.617 |
| S4-sem-lock | grype | direto | 0 | 0 | 0 | 9 | 0.0 | 2.952 | 2.952 | 0.0 |
| S4-sem-lock | grype | syft-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 3.039 | 5.042 | 2.09 |
| S4-sem-lock | grype | syft-spdx | 0 | 0 | 0 | 9 | 0.0 | 2.865 | 4.813 | 1.861 |
| S4-sem-lock | grype | syft-img-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 2.682 | 4.394 | 1.442 |
| S4-sem-lock | grype | syft-img-spdx | 9 | 9 | 0 | 0 | 1.0 | 2.668 | 4.315 | 1.363 |
| S4-sem-lock | grype | trivy-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 2.581 | 2.789 | -0.163 |
| S4-sem-lock | grype | trivy-spdx | 0 | 0 | 0 | 9 | 0.0 | 2.579 | 2.779 | -0.173 |
| S4-sem-lock | grype | trivy-rootfs-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 2.67 | 2.859 | -0.094 |
| S4-sem-lock | grype | trivy-rootfs-spdx | 9 | 9 | 0 | 0 | 1.0 | 2.657 | 2.849 | -0.103 |
| S4-sem-lock | trivy | direto | 0 | 0 | 0 | 9 | 0.0 | 0.188 | 0.188 | 0.0 |
| S4-sem-lock | trivy | syft-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.117 | 2.12 | 1.932 |
| S4-sem-lock | trivy | syft-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.121 | 2.069 | 1.881 |
| S4-sem-lock | trivy | syft-img-cyclonedx | 10 | 9 | 1 | 0 | 1.0 | 0.128 | 1.84 | 1.652 |
| S4-sem-lock | trivy | syft-img-spdx | 10 | 9 | 1 | 0 | 1.0 | 0.139 | 1.786 | 1.598 |
| S4-sem-lock | trivy | trivy-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.115 | 0.324 | 0.136 |
| S4-sem-lock | trivy | trivy-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.116 | 0.316 | 0.128 |
| S4-sem-lock | trivy | trivy-rootfs-cyclonedx | 10 | 9 | 1 | 0 | 1.0 | 0.128 | 0.316 | 0.128 |
| S4-sem-lock | trivy | trivy-rootfs-spdx | 10 | 9 | 1 | 0 | 1.0 | 0.136 | 0.329 | 0.141 |
| S4-sem-lock | osv-scanner | direto | 0 | 0 | 0 | 9 | 0.0 | 0.324 | 0.324 | 0.0 |
| S4-sem-lock | osv-scanner | syft-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.112 | 2.116 | 1.791 |
| S4-sem-lock | osv-scanner | syft-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.116 | 2.064 | 1.74 |
| S4-sem-lock | osv-scanner | syft-img-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 11.568 | 13.28 | 12.956 |
| S4-sem-lock | osv-scanner | syft-img-spdx | 9 | 9 | 0 | 0 | 1.0 | 11.418 | 13.065 | 12.74 |
| S4-sem-lock | osv-scanner | trivy-cyclonedx | 0 | 0 | 0 | 9 | 0.0 | 0.105 | 0.314 | -0.011 |
| S4-sem-lock | osv-scanner | trivy-spdx | 0 | 0 | 0 | 9 | 0.0 | 0.101 | 0.302 | -0.023 |
| S4-sem-lock | osv-scanner | trivy-rootfs-cyclonedx | 9 | 9 | 0 | 0 | 1.0 | 11.407 | 11.595 | 11.271 |
| S4-sem-lock | osv-scanner | trivy-rootfs-spdx | 9 | 9 | 0 | 0 | 1.0 | 11.566 | 11.759 | 11.434 |

| cenário | gerador | formato | comp. | VP | ausentes | extras | cobertura | jaccard | t_ger |
|---|---|---|---|---|---|---|---|---|---|
| S1-lockfile | syft | cyclonedx | 112 | 111 | 0 | 1 | 1.0 | 0.9911 | 0.973 |
| S1-lockfile | syft | spdx | 112 | 111 | 0 | 1 | 1.0 | 0.9911 | 1.022 |
| S1-lockfile | syft-img | cyclonedx | 1 | 0 | 111 | 1 | 0.0 | 0.0 | 0.934 |
| S1-lockfile | syft-img | spdx | 1 | 0 | 111 | 1 | 0.0 | 0.0 | 0.939 |
| S1-lockfile | trivy | cyclonedx | 111 | 111 | 0 | 0 | 1.0 | 1.0 | 0.128 |
| S1-lockfile | trivy | spdx | 111 | 111 | 0 | 0 | 1.0 | 1.0 | 0.126 |
| S1-lockfile | trivy-rootfs | cyclonedx | 1 | 0 | 111 | 1 | 0.0 | 0.0 | 0.123 |
| S1-lockfile | trivy-rootfs | spdx | 1 | 0 | 111 | 1 | 0.0 | 0.0 | 0.121 |
| S2-instalado | syft | cyclonedx | 112 | 111 | 0 | 1 | 1.0 | 0.9911 | 1.528 |
| S2-instalado | syft | spdx | 112 | 111 | 0 | 1 | 1.0 | 0.9911 | 1.515 |
| S2-instalado | syft-img | cyclonedx | 113 | 111 | 0 | 2 | 1.0 | 0.9823 | 1.506 |
| S2-instalado | syft-img | spdx | 113 | 111 | 0 | 2 | 1.0 | 0.9823 | 1.517 |
| S2-instalado | trivy | cyclonedx | 111 | 111 | 0 | 0 | 1.0 | 1.0 | 0.214 |
| S2-instalado | trivy | spdx | 111 | 111 | 0 | 0 | 1.0 | 1.0 | 0.216 |
| S2-instalado | trivy-rootfs | cyclonedx | 113 | 111 | 0 | 2 | 1.0 | 0.9823 | 0.188 |
| S2-instalado | trivy-rootfs | spdx | 113 | 111 | 0 | 2 | 1.0 | 0.9823 | 0.192 |
| S3-manifesto | syft | cyclonedx | 0 | 0 | 111 | 0 | 0.0 | 0.0 | 1.082 |
| S3-manifesto | syft | spdx | 0 | 0 | 111 | 0 | 0.0 | 0.0 | 1.105 |
| S3-manifesto | syft-img | cyclonedx | 1 | 0 | 111 | 1 | 0.0 | 0.0 | 1.215 |
| S3-manifesto | syft-img | spdx | 1 | 0 | 111 | 1 | 0.0 | 0.0 | 1.216 |
| S3-manifesto | trivy | cyclonedx | 0 | 0 | 111 | 0 | 0.0 | 0.0 | 0.159 |
| S3-manifesto | trivy | spdx | 0 | 0 | 111 | 0 | 0.0 | 0.0 | 0.132 |
| S3-manifesto | trivy-rootfs | cyclonedx | 1 | 0 | 111 | 1 | 0.0 | 0.0 | 0.137 |
| S3-manifesto | trivy-rootfs | spdx | 1 | 0 | 111 | 1 | 0.0 | 0.0 | 0.136 |
| S4-sem-lock | syft | cyclonedx | 0 | 0 | 111 | 0 | 0.0 | 0.0 | 2.003 |
| S4-sem-lock | syft | spdx | 0 | 0 | 111 | 0 | 0.0 | 0.0 | 1.948 |
| S4-sem-lock | syft-img | cyclonedx | 113 | 111 | 0 | 2 | 1.0 | 0.9823 | 1.712 |
| S4-sem-lock | syft-img | spdx | 113 | 111 | 0 | 2 | 1.0 | 0.9823 | 1.647 |
| S4-sem-lock | trivy | cyclonedx | 0 | 0 | 111 | 0 | 0.0 | 0.0 | 0.208 |
| S4-sem-lock | trivy | spdx | 0 | 0 | 111 | 0 | 0.0 | 0.0 | 0.2 |
| S4-sem-lock | trivy-rootfs | cyclonedx | 113 | 111 | 0 | 2 | 1.0 | 0.9823 | 0.188 |
| S4-sem-lock | trivy-rootfs | spdx | 113 | 111 | 0 | 2 | 1.0 | 0.9823 | 0.193 |
