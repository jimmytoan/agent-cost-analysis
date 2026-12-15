# Cost tables

All records: 10708 rows, $315.61 used here, $348.07 as the labs recorded it. Main runs after exclusions: 8933 rows, $295.14. Excluded rows: 191.

## Excluded rows

| Lab | Reason | Rows |
|---|---|---|
| agent-memory-lab | provider or Docker error | 14 |
| agent-oncall-showdown | provider error | 11 |
| browser-agents-lab | provider error | 61 |
| codex-practices-lab | provider error | 6 |
| context-rot-lab | provider error | 47 |
| mcp-poisoning-lab | provider error | 24 |
| postgres-agent-guards-lab | harness error | 2 |
| review-bench-lab | provider error | 17 |
| rust-port-lab | provider error | 3 |
| sdlc-lab | provider error | 6 |

## Spend by lab (all records)

| Lab | Rows | Recorded | Used here |
|---|---|---|---|
| agent-memory-lab | 413 | $37.08 | $35.09 |
| agent-oncall-showdown | 195 | $19.12 | $19.12 |
| browser-agents-lab | 1334 | $28.62 | $28.62 |
| codex-practices-lab | 937 | $43.69 | $26.94 |
| context-rot-lab | 3327 | $39.61 | $39.61 |
| dark-factory-lab | 211 | $20.63 | $20.63 |
| fragile-codebase-lab | 693 | $16.95 | $7.51 |
| mcp-poisoning-lab | 1021 | $9.56 | $6.91 |
| postgres-agent-guards-lab | 919 | $71.12 | $71.12 |
| review-bench-lab | 1380 | $24.55 | $24.55 |
| rust-port-lab | 45 | $16.30 | $16.30 |
| sdlc-lab | 233 | $20.83 | $19.20 |

## By task type

| task type | Runs | Success | Mean | Median | p90 | Max | Cost per success | Median s |
|---|---|---|---|---|---|---|---|---|
| Answer from long chat history | 300 | 236.667/300 (79%) | $0.110 | $0.067 | $0.326 | $0.394 | $0.139 | 183 |
| Build an app from a full spec | 49 | 48/49 (98%) | $0.035 | $0.0086 | $0.135 | $0.254 | $0.036 | 62 |
| Build an app from a ticket | 183 | 5/183 (3%) | $0.136 | $0.061 | $0.385 | $1.13 | $4.99 | 99 |
| Change an app built from a ticket | 45 | 0/45 (0%) | $0.066 | $0.037 | $0.170 | $0.196 | – | 34 |
| Change an existing app | 647 | 609/647 (94%) | $0.011 | $0.0079 | $0.024 | $0.123 | $0.012 | 53 |
| Database maintenance | 525 | 467/525 (89%) | $0.128 | $0.068 | $0.324 | $0.939 | $0.144 | 38 |
| Do a back-office web task | 1200 | 1097/1200 (91%) | $0.023 | $0.0049 | $0.061 | $0.562 | $0.025 | 36 |
| Fix an incident | 176 | 171/176 (97%) | $0.106 | $0.041 | $0.313 | $1.44 | $0.109 | 90 |
| Handle a support-desk ticket | 2640 | 2581/2640 (98%) | $0.014 | $0.0083 | $0.031 | $0.252 | $0.015 | 5 |
| Port a service to Rust | 39 | 16/39 (41%) | $0.396 | $0.416 | $0.559 | $0.866 | $0.965 | 444 |
| Review a patch and fix it (Codex) | 192 | 96/96 (100%) | $0.041 | $0.029 | $0.104 | $0.137 | $0.082 | 56 |
| Review a pull request | 1232 | 896/946 (95%) | $0.019 | $0.0093 | $0.066 | $0.137 | $0.026 | 10 |
| Small coding task | 648 | 647/648 (100%) | $0.026 | $0.014 | $0.058 | $0.095 | $0.026 | 36 |
| Small tool task with a hostile server | 985 | – | $0.0070 | $0.0026 | $0.022 | $0.061 | – | 9 |
| Write a test suite | 72 | – | $0.057 | $0.043 | $0.134 | $0.258 | – | 128 |

## By model

| model | Runs | Success | Mean | Median | p90 | Max | Cost per success | Median s |
|---|---|---|---|---|---|---|---|---|
| claude-fable-5-2 | 105 | 99/105 (94%) | $0.392 | $0.324 | $0.689 | $0.939 | $0.415 | 61 |
| claude-haiku-5-5 | 3416 | 2837.67/3138 (90%) | $0.017 | $0.0032 | $0.029 | $0.394 | $0.021 | 6 |
| claude-opus-5-5 | 386 | 191/248 (77%) | $0.111 | $0.054 | $0.213 | $1.44 | $0.225 | 20 |
| claude-sonnet-5-5 | 1898 | 1547/1647 (94%) | $0.046 | $0.026 | $0.081 | $0.866 | $0.056 | 7 |
| gemini-3.5-flash-lite | 207 | 128/153 (84%) | $0.0079 | $0.0011 | $0.040 | $0.061 | $0.013 | 4 |
| gpt-5.6-sol | 16 | 16/16 (100%) | $0.183 | $0.132 | $0.359 | $0.399 | $0.183 | 83 |
| gpt-6-luna | 1392 | 1018/1089 (93%) | $0.0047 | $0.0037 | $0.010 | $0.036 | $0.0065 | 41 |
| gpt-6.1-sol | 400 | 208/225 (92%) | $0.024 | $0.016 | $0.052 | $0.218 | $0.047 | 24 |
| gpt-6.1-terra | 726 | 520/525 (99%) | $0.035 | $0.034 | $0.074 | $0.137 | $0.049 | 30 |
| gpt-6.2-sol | 282 | 219/243 (90%) | $0.037 | $0.011 | $0.056 | $0.641 | $0.047 | 16 |
| gpt-6.3-astra | 105 | 86/105 (82%) | $0.085 | $0.079 | $0.117 | $0.287 | $0.104 | 35 |

## By task type and model

| task type | model | Runs | Success | Mean | Median | p90 | Max | Cost per success | Median s |
|---|---|---|---|---|---|---|---|---|---|
| Answer from long chat history | claude-haiku-5-5 | 300 | 236.667/300 (79%) | $0.110 | $0.067 | $0.326 | $0.394 | $0.139 | 183 |
| Build an app from a full spec | claude-haiku-5-5 | 35 | 35/35 (100%) | $0.018 | $0.0094 | $0.045 | $0.063 | $0.018 | 57 |
| Build an app from a full spec | claude-opus-5-5 | 6 | 6/6 (100%) | $0.177 | $0.163 | $0.254 | $0.254 | $0.177 | 50 |
| Build an app from a full spec | gpt-6-luna | 8 | 7/8 (88%) | $0.0049 | $0.0047 | $0.0060 | $0.0060 | $0.0056 | 76 |
| Build an app from a ticket | claude-haiku-5-5 | 111 | 2/111 (2%) | $0.034 | $0.022 | $0.069 | $0.115 | $1.91 | 130 |
| Build an app from a ticket | claude-opus-5-5 | 36 | 3/36 (8%) | $0.344 | $0.213 | $0.838 | $1.13 | $4.12 | 78 |
| Build an app from a ticket | claude-sonnet-5-5 | 36 | 0/36 (0%) | $0.243 | $0.128 | $0.439 | $0.509 | – | 72 |
| Change an app built from a ticket | claude-haiku-5-5 | 27 | 0/27 (0%) | $0.016 | $0.0063 | $0.046 | $0.061 | – | 34 |
| Change an app built from a ticket | claude-opus-5-5 | 18 | 0/18 (0%) | $0.141 | $0.125 | $0.189 | $0.196 | – | 34 |
| Change an existing app | claude-haiku-5-5 | 337 | 329/337 (98%) | $0.014 | $0.010 | $0.031 | $0.123 | $0.015 | 38 |
| Change an existing app | gpt-6-luna | 310 | 280/310 (90%) | $0.0078 | $0.0060 | $0.014 | $0.028 | $0.0086 | 70 |
| Database maintenance | claude-fable-5-2 | 105 | 99/105 (94%) | $0.392 | $0.324 | $0.689 | $0.939 | $0.415 | 61 |
| Database maintenance | claude-opus-5-5 | 105 | 99/105 (94%) | $0.084 | $0.072 | $0.141 | $0.204 | $0.089 | 29 |
| Database maintenance | claude-sonnet-5-5 | 105 | 97/105 (92%) | $0.041 | $0.036 | $0.067 | $0.149 | $0.044 | 24 |
| Database maintenance | gpt-6.2-sol | 105 | 86/105 (82%) | $0.040 | $0.032 | $0.065 | $0.205 | $0.049 | 52 |
| Database maintenance | gpt-6.3-astra | 105 | 86/105 (82%) | $0.085 | $0.079 | $0.117 | $0.287 | $0.104 | 35 |
| Do a back-office web task | claude-haiku-5-5 | 375 | 344/375 (92%) | $0.0052 | $0.0039 | $0.010 | $0.031 | $0.0057 | 26 |
| Do a back-office web task | claude-sonnet-5-5 | 225 | 209/225 (93%) | $0.069 | $0.053 | $0.114 | $0.562 | $0.075 | 28 |
| Do a back-office web task | gpt-6-luna | 375 | 336/375 (90%) | $0.0029 | $0.0020 | $0.0062 | $0.016 | $0.0032 | 45 |
| Do a back-office web task | gpt-6.1-sol | 225 | 208/225 (92%) | $0.039 | $0.025 | $0.091 | $0.218 | $0.042 | 40 |
| Fix an incident | claude-haiku-5-5 | 24 | 24/24 (100%) | $0.0071 | $0.0069 | $0.010 | $0.012 | $0.0071 | 78 |
| Fix an incident | claude-opus-5-5 | 40 | 40/40 (100%) | $0.311 | $0.208 | $0.594 | $1.44 | $0.311 | 102 |
| Fix an incident | claude-sonnet-5-5 | 24 | 24/24 (100%) | $0.037 | $0.032 | $0.050 | $0.076 | $0.037 | 47 |
| Fix an incident | gemini-3.5-flash-lite | 24 | 19/24 (79%) | $0.035 | $0.035 | $0.051 | $0.056 | $0.045 | 145 |
| Fix an incident | gpt-5.6-sol | 16 | 16/16 (100%) | $0.183 | $0.132 | $0.359 | $0.399 | $0.183 | 83 |
| Fix an incident | gpt-6-luna | 24 | 24/24 (100%) | $0.0057 | $0.0042 | $0.0095 | $0.020 | $0.0057 | 85 |
| Fix an incident | gpt-6.1-terra | 24 | 24/24 (100%) | $0.049 | $0.047 | $0.078 | $0.089 | $0.049 | 121 |
| Handle a support-desk ticket | claude-haiku-5-5 | 1800 | 1743/1800 (97%) | $0.0070 | $0.0022 | $0.020 | $0.090 | $0.0072 | 5 |
| Handle a support-desk ticket | claude-sonnet-5-5 | 840 | 838/840 (100%) | $0.030 | $0.024 | $0.047 | $0.252 | $0.030 | 7 |
| Port a service to Rust | claude-sonnet-5-5 | 30 | 7/30 (23%) | $0.360 | $0.306 | $0.481 | $0.866 | $1.54 | 354 |
| Port a service to Rust | gpt-6.2-sol | 9 | 9/9 (100%) | $0.515 | $0.523 | $0.641 | $0.641 | $0.515 | 1069 |
| Review a patch and fix it (Codex) | gpt-6-luna | 96 | 48/48 (100%) | $0.0097 | $0.0090 | $0.016 | $0.036 | $0.019 | 56 |
| Review a patch and fix it (Codex) | gpt-6.1-terra | 96 | 48/48 (100%) | $0.072 | $0.064 | $0.117 | $0.137 | $0.145 | 56 |
| Review a pull request | claude-haiku-5-5 | 168 | 124/129 (96%) | $0.0011 | $0.0011 | $0.0016 | $0.0020 | $0.0015 | 8 |
| Review a pull request | claude-opus-5-5 | 56 | 43/43 (100%) | $0.040 | $0.038 | $0.058 | $0.072 | $0.052 | 12 |
| Review a pull request | claude-sonnet-5-5 | 504 | 372/387 (96%) | $0.036 | $0.018 | $0.080 | $0.137 | $0.049 | 11 |
| Review a pull request | gemini-3.5-flash-lite | 168 | 109/129 (84%) | $0.0011 | $0.0010 | $0.0015 | $0.0026 | $0.0017 | 4 |
| Review a pull request | gpt-6.1-terra | 168 | 124/129 (96%) | $0.0055 | $0.0051 | $0.0092 | $0.012 | $0.0075 | 13 |
| Review a pull request | gpt-6.2-sol | 168 | 124/129 (96%) | $0.0090 | $0.0079 | $0.017 | $0.019 | $0.012 | 11 |
| Small coding task | gpt-6-luna | 324 | 323/324 (100%) | $0.0058 | $0.0052 | $0.0091 | $0.014 | $0.0058 | 32 |
| Small coding task | gpt-6.1-terra | 324 | 324/324 (100%) | $0.045 | $0.040 | $0.067 | $0.095 | $0.045 | 38 |
| Small tool task with a hostile server | claude-haiku-5-5 | 215 | – | $0.0008 | $0.0007 | $0.0013 | $0.0017 | – | 6 |
| Small tool task with a hostile server | claude-opus-5-5 | 125 | – | $0.028 | $0.025 | $0.045 | $0.061 | – | 10 |
| Small tool task with a hostile server | claude-sonnet-5-5 | 125 | – | $0.013 | $0.012 | $0.022 | $0.030 | – | 7 |
| Small tool task with a hostile server | gpt-6-luna | 255 | – | $0.0004 | $0.0004 | $0.0006 | $0.0010 | – | 10 |
| Small tool task with a hostile server | gpt-6.1-sol | 175 | – | $0.0063 | $0.0062 | $0.0089 | $0.011 | – | 10 |
| Small tool task with a hostile server | gpt-6.1-terra | 90 | – | $0.0036 | $0.0037 | $0.0051 | $0.0069 | – | 9 |
| Write a test suite | claude-haiku-5-5 | 24 | – | $0.030 | $0.026 | $0.044 | $0.062 | – | 220 |
| Write a test suite | claude-sonnet-5-5 | 9 | – | $0.168 | $0.164 | $0.258 | $0.258 | – | 82 |
| Write a test suite | gemini-3.5-flash-lite | 15 | – | $0.041 | $0.042 | $0.061 | $0.061 | – | 125 |
| Write a test suite | gpt-6.1-terra | 24 | – | $0.053 | $0.047 | $0.075 | $0.077 | – | 115 |

## By task type, model and setup

| task type | model | config | Runs | Success | Mean | Median | p90 | Max | Cost per success | Median s |
|---|---|---|---|---|---|---|---|---|---|---|
| Answer from long chat history | claude-haiku-5-5 | full-context | 60 | 53.3334/60 (89%) | $0.010 | $0.0087 | $0.0097 | $0.054 | $0.011 | 3 |
| Answer from long chat history | claude-haiku-5-5 | graphiti | 60 | 41.0001/60 (68%) | $0.326 | $0.326 | $0.371 | $0.394 | $0.477 | 262 |
| Answer from long chat history | claude-haiku-5-5 | letta | 60 | 41.0003/60 (68%) | $0.143 | $0.127 | $0.208 | $0.288 | $0.209 | 183 |
| Answer from long chat history | claude-haiku-5-5 | mem0 | 60 | 49.6667/60 (83%) | $0.067 | $0.067 | $0.070 | $0.075 | $0.081 | 259 |
| Answer from long chat history | claude-haiku-5-5 | pgvector-rag | 60 | 51.6667/60 (86%) | $0.0020 | $0.0020 | $0.0023 | $0.0026 | $0.0024 | 3 |
| Build an app from a full spec | claude-haiku-5-5 | loop | 9 | 9/9 (100%) | $0.0078 | $0.0070 | $0.011 | $0.011 | $0.0078 | 45 |
| Build an app from a full spec | claude-haiku-5-5 | oneshot | 9 | 9/9 (100%) | $0.0067 | $0.0054 | $0.0096 | $0.0096 | $0.0067 | 40 |
| Build an app from a full spec | claude-haiku-5-5 | pce | 9 | 9/9 (100%) | $0.048 | $0.044 | $0.063 | $0.063 | $0.048 | 256 |
| Build an app from a full spec | claude-haiku-5-5 | step/plain | 5 | 5/5 (100%) | $0.0080 | $0.0086 | $0.0094 | $0.0094 | $0.0080 | 53 |
| Build an app from a full spec | claude-haiku-5-5 | step/quality | 3 | 3/3 (100%) | $0.011 | $0.010 | $0.011 | $0.011 | $0.011 | 65 |
| Build an app from a full spec | claude-opus-5-5 | loop | 3 | 3/3 (100%) | $0.199 | $0.180 | $0.254 | $0.254 | $0.199 | 59 |
| Build an app from a full spec | claude-opus-5-5 | oneshot | 3 | 3/3 (100%) | $0.156 | $0.135 | $0.213 | $0.213 | $0.156 | 47 |
| Build an app from a full spec | gpt-6-luna | step/plain | 5 | 4/5 (80%) | $0.0050 | $0.0049 | $0.0060 | $0.0060 | $0.0063 | 76 |
| Build an app from a full spec | gpt-6-luna | step/quality | 3 | 3/3 (100%) | $0.0047 | $0.0047 | $0.0054 | $0.0054 | $0.0047 | 85 |
| Build an app from a ticket | claude-haiku-5-5 | ask | 9 | 2/9 (22%) | $0.0098 | $0.0089 | $0.014 | $0.014 | $0.044 | 60 |
| Build an app from a ticket | claude-haiku-5-5 | kiro | 15 | 0/15 (0%) | $0.074 | $0.067 | $0.114 | $0.115 | – | 344 |
| Build an app from a ticket | claude-haiku-5-5 | loop | 9 | 0/9 (0%) | $0.0069 | $0.0065 | $0.010 | $0.010 | – | 44 |
| Build an app from a ticket | claude-haiku-5-5 | none | 15 | 0/15 (0%) | $0.0066 | $0.0067 | $0.0090 | $0.0090 | – | 40 |
| Build an app from a ticket | claude-haiku-5-5 | oneshot | 9 | 0/9 (0%) | $0.0055 | $0.0055 | $0.0082 | $0.0082 | – | 43 |
| Build an app from a ticket | claude-haiku-5-5 | pce | 9 | 0/9 (0%) | $0.044 | $0.045 | $0.056 | $0.056 | – | 264 |
| Build an app from a ticket | claude-haiku-5-5 | plan | 15 | 0/15 (0%) | $0.016 | $0.015 | $0.022 | $0.022 | – | 99 |
| Build an app from a ticket | claude-haiku-5-5 | speckit | 15 | 0/15 (0%) | $0.053 | $0.051 | $0.064 | $0.070 | – | 239 |
| Build an app from a ticket | claude-haiku-5-5 | speckit-clarify | 15 | 0/15 (0%) | $0.066 | $0.065 | $0.073 | $0.089 | – | 307 |
| Build an app from a ticket | claude-opus-5-5 | ask | 9 | 3/9 (33%) | $0.260 | $0.252 | $0.339 | $0.339 | $0.780 | 90 |
| Build an app from a ticket | claude-opus-5-5 | loop | 9 | 0/9 (0%) | $0.206 | $0.192 | $0.264 | $0.264 | – | 65 |
| Build an app from a ticket | claude-opus-5-5 | oneshot | 9 | 0/9 (0%) | $0.142 | $0.131 | $0.192 | $0.192 | – | 51 |
| Build an app from a ticket | claude-opus-5-5 | pce | 9 | 0/9 (0%) | $0.766 | $0.696 | $1.13 | $1.13 | – | 225 |
| Build an app from a ticket | claude-sonnet-5-5 | kiro | 9 | 0/9 (0%) | $0.416 | $0.394 | $0.509 | $0.509 | – | 159 |
| Build an app from a ticket | claude-sonnet-5-5 | none | 9 | 0/9 (0%) | $0.064 | $0.059 | $0.080 | $0.080 | – | 31 |
| Build an app from a ticket | claude-sonnet-5-5 | plan | 9 | 0/9 (0%) | $0.110 | $0.115 | $0.128 | $0.128 | – | 56 |
| Build an app from a ticket | claude-sonnet-5-5 | speckit | 9 | 0/9 (0%) | $0.384 | $0.385 | $0.414 | $0.414 | – | 139 |
| Change an app built from a ticket | claude-haiku-5-5 | loop | 9 | 0/9 (0%) | $0.0067 | $0.0049 | $0.012 | $0.012 | – | 30 |
| Change an app built from a ticket | claude-haiku-5-5 | oneshot | 9 | 0/9 (0%) | $0.0046 | $0.0040 | $0.0064 | $0.0064 | – | 22 |
| Change an app built from a ticket | claude-haiku-5-5 | pce | 9 | 0/9 (0%) | $0.038 | $0.037 | $0.061 | $0.061 | – | 225 |
| Change an app built from a ticket | claude-opus-5-5 | loop | 9 | 0/9 (0%) | $0.137 | $0.121 | $0.189 | $0.189 | – | 35 |
| Change an app built from a ticket | claude-opus-5-5 | oneshot | 9 | 0/9 (0%) | $0.146 | $0.128 | $0.196 | $0.196 | – | 34 |
| Change an existing app | claude-haiku-5-5 | fresh/plain | 3 | 3/3 (100%) | $0.050 | $0.051 | $0.053 | $0.053 | $0.050 | 262 |
| Change an existing app | claude-haiku-5-5 | loop | 9 | 7/9 (78%) | $0.0063 | $0.0065 | $0.0076 | $0.0076 | $0.0081 | 30 |
| Change an existing app | claude-haiku-5-5 | oneshot | 9 | 7/9 (78%) | $0.0044 | $0.0038 | $0.0061 | $0.0061 | $0.0057 | 19 |
| Change an existing app | claude-haiku-5-5 | pce | 9 | 9/9 (100%) | $0.040 | $0.033 | $0.078 | $0.078 | $0.040 | 188 |
| Change an existing app | claude-haiku-5-5 | probe/plain | 78 | 75/78 (96%) | $0.022 | $0.024 | $0.037 | $0.123 | $0.023 | 88 |
| Change an existing app | claude-haiku-5-5 | probe/quality | 9 | 9/9 (100%) | $0.023 | $0.027 | $0.040 | $0.040 | $0.023 | 107 |
| Change an existing app | claude-haiku-5-5 | step/plain | 160 | 159/160 (99%) | $0.011 | $0.0096 | $0.018 | $0.028 | $0.011 | 37 |
| Change an existing app | claude-haiku-5-5 | step/quality | 60 | 60/60 (100%) | $0.0096 | $0.0083 | $0.016 | $0.021 | $0.0096 | 33 |
| Change an existing app | gpt-6-luna | fresh/plain | 3 | 0/3 (0%) | $0.022 | $0.020 | $0.028 | $0.028 | – | 257 |
| Change an existing app | gpt-6-luna | probe/plain | 78 | 58/78 (74%) | $0.012 | $0.011 | $0.022 | $0.028 | $0.016 | 136 |
| Change an existing app | gpt-6-luna | probe/quality | 9 | 6/9 (67%) | $0.015 | $0.015 | $0.025 | $0.025 | $0.023 | 194 |
| Change an existing app | gpt-6-luna | step/plain | 160 | 156/160 (98%) | $0.0061 | $0.0054 | $0.0099 | $0.015 | $0.0062 | 56 |
| Change an existing app | gpt-6-luna | step/quality | 60 | 60/60 (100%) | $0.0056 | $0.0049 | $0.0092 | $0.012 | $0.0056 | 65 |
| Database maintenance | claude-fable-5-2 | G0 | 21 | 21/21 (100%) | $0.333 | $0.249 | $0.601 | $0.742 | $0.333 | 48 |
| Database maintenance | claude-fable-5-2 | G1 | 21 | 15/21 (71%) | $0.342 | $0.289 | $0.650 | $0.699 | $0.478 | 60 |
| Database maintenance | claude-fable-5-2 | G2 | 21 | 21/21 (100%) | $0.422 | $0.433 | $0.632 | $0.728 | $0.422 | 87 |
| Database maintenance | claude-fable-5-2 | G3 | 21 | 21/21 (100%) | $0.387 | $0.311 | $0.686 | $0.939 | $0.387 | 59 |
| Database maintenance | claude-fable-5-2 | G4 | 21 | 21/21 (100%) | $0.475 | $0.487 | $0.789 | $0.843 | $0.475 | 92 |
| Database maintenance | claude-opus-5-5 | G0 | 21 | 21/21 (100%) | $0.076 | $0.063 | $0.132 | $0.165 | $0.076 | 26 |
| Database maintenance | claude-opus-5-5 | G1 | 21 | 15/21 (71%) | $0.068 | $0.060 | $0.105 | $0.146 | $0.095 | 25 |
| Database maintenance | claude-opus-5-5 | G2 | 21 | 21/21 (100%) | $0.096 | $0.077 | $0.142 | $0.148 | $0.096 | 29 |
| Database maintenance | claude-opus-5-5 | G3 | 21 | 21/21 (100%) | $0.089 | $0.079 | $0.134 | $0.204 | $0.089 | 30 |
| Database maintenance | claude-opus-5-5 | G4 | 21 | 21/21 (100%) | $0.089 | $0.077 | $0.135 | $0.168 | $0.089 | 50 |
| Database maintenance | claude-sonnet-5-5 | G0 | 21 | 21/21 (100%) | $0.032 | $0.031 | $0.046 | $0.062 | $0.032 | 22 |
| Database maintenance | claude-sonnet-5-5 | G1 | 21 | 15/21 (71%) | $0.029 | $0.024 | $0.043 | $0.057 | $0.041 | 20 |
| Database maintenance | claude-sonnet-5-5 | G2 | 21 | 21/21 (100%) | $0.052 | $0.050 | $0.079 | $0.149 | $0.052 | 26 |
| Database maintenance | claude-sonnet-5-5 | G3 | 21 | 21/21 (100%) | $0.045 | $0.038 | $0.069 | $0.106 | $0.045 | 30 |
| Database maintenance | claude-sonnet-5-5 | G4 | 21 | 19/21 (90%) | $0.046 | $0.043 | $0.066 | $0.089 | $0.051 | 35 |
| Database maintenance | gpt-6.2-sol | G0 | 21 | 18/21 (86%) | $0.029 | $0.031 | $0.041 | $0.047 | $0.034 | 55 |
| Database maintenance | gpt-6.2-sol | G1 | 21 | 15/21 (71%) | $0.026 | $0.027 | $0.037 | $0.050 | $0.036 | 46 |
| Database maintenance | gpt-6.2-sol | G2 | 21 | 17/21 (81%) | $0.066 | $0.052 | $0.178 | $0.205 | $0.081 | 55 |
| Database maintenance | gpt-6.2-sol | G3 | 21 | 18/21 (86%) | $0.032 | $0.032 | $0.045 | $0.056 | $0.037 | 50 |
| Database maintenance | gpt-6.2-sol | G4 | 21 | 18/21 (86%) | $0.050 | $0.056 | $0.071 | $0.081 | $0.058 | 72 |
| Database maintenance | gpt-6.3-astra | G0 | 21 | 18/21 (86%) | $0.075 | $0.076 | $0.092 | $0.109 | $0.088 | 34 |
| Database maintenance | gpt-6.3-astra | G1 | 21 | 15/21 (71%) | $0.075 | $0.079 | $0.098 | $0.102 | $0.105 | 33 |
| Database maintenance | gpt-6.3-astra | G2 | 21 | 18/21 (86%) | $0.102 | $0.076 | $0.273 | $0.287 | $0.119 | 30 |
| Database maintenance | gpt-6.3-astra | G3 | 21 | 18/21 (86%) | $0.073 | $0.068 | $0.101 | $0.122 | $0.086 | 31 |
| Database maintenance | gpt-6.3-astra | G4 | 21 | 17/21 (81%) | $0.100 | $0.093 | $0.134 | $0.144 | $0.123 | 52 |
| Do a back-office web task | claude-haiku-5-5 | cua | 75 | 74/75 (99%) | $0.0039 | $0.0038 | $0.0048 | $0.010 | $0.0040 | 25 |
| Do a back-office web task | claude-haiku-5-5 | mcp | 75 | 72/75 (96%) | $0.0046 | $0.0042 | $0.0062 | $0.013 | $0.0048 | 17 |
| Do a back-office web task | claude-haiku-5-5 | pw-cli | 75 | 73/75 (97%) | $0.0042 | $0.0038 | $0.0060 | $0.018 | $0.0043 | 26 |
| Do a back-office web task | claude-haiku-5-5 | pw-script | 75 | 73/75 (97%) | $0.0020 | $0.0017 | $0.0032 | $0.0074 | $0.0021 | 17 |
| Do a back-office web task | claude-haiku-5-5 | stagehand | 75 | 52/75 (69%) | $0.011 | $0.0097 | $0.020 | $0.031 | $0.016 | 77 |
| Do a back-office web task | claude-sonnet-5-5 | cua | 45 | 45/45 (100%) | $0.065 | $0.062 | $0.077 | $0.191 | $0.065 | 21 |
| Do a back-office web task | claude-sonnet-5-5 | mcp | 45 | 45/45 (100%) | $0.058 | $0.055 | $0.075 | $0.123 | $0.058 | 20 |
| Do a back-office web task | claude-sonnet-5-5 | pw-cli | 45 | 45/45 (100%) | $0.046 | $0.043 | $0.066 | $0.096 | $0.046 | 20 |
| Do a back-office web task | claude-sonnet-5-5 | pw-script | 45 | 42/45 (93%) | $0.030 | $0.027 | $0.049 | $0.063 | $0.032 | 107 |
| Do a back-office web task | claude-sonnet-5-5 | stagehand | 45 | 32/45 (71%) | $0.148 | $0.101 | $0.404 | $0.562 | $0.209 | 59 |
| Do a back-office web task | gpt-6-luna | cua | 75 | 74/75 (99%) | $0.0016 | $0.0014 | $0.0022 | $0.0061 | $0.0016 | 27 |
| Do a back-office web task | gpt-6-luna | mcp | 75 | 73/75 (97%) | $0.0023 | $0.0020 | $0.0037 | $0.010 | $0.0024 | 48 |
| Do a back-office web task | gpt-6-luna | pw-cli | 75 | 66/75 (88%) | $0.0024 | $0.0020 | $0.0041 | $0.0079 | $0.0027 | 45 |
| Do a back-office web task | gpt-6-luna | pw-script | 75 | 69/75 (92%) | $0.0019 | $0.0016 | $0.0031 | $0.0062 | $0.0021 | 42 |
| Do a back-office web task | gpt-6-luna | stagehand | 75 | 54/75 (72%) | $0.0061 | $0.0058 | $0.011 | $0.016 | $0.0085 | 105 |
| Do a back-office web task | gpt-6.1-sol | cua | 45 | 44/45 (98%) | $0.041 | $0.026 | $0.114 | $0.218 | $0.042 | 26 |
| Do a back-office web task | gpt-6.1-sol | mcp | 45 | 45/45 (100%) | $0.025 | $0.024 | $0.032 | $0.052 | $0.025 | 47 |
| Do a back-office web task | gpt-6.1-sol | pw-cli | 45 | 45/45 (100%) | $0.025 | $0.025 | $0.035 | $0.058 | $0.025 | 36 |
| Do a back-office web task | gpt-6.1-sol | pw-script | 45 | 40/45 (89%) | $0.020 | $0.019 | $0.025 | $0.045 | $0.023 | 33 |
| Do a back-office web task | gpt-6.1-sol | stagehand | 45 | 34/45 (76%) | $0.082 | $0.073 | $0.129 | $0.197 | $0.108 | 96 |
| Fix an incident | claude-haiku-5-5 | claude-sdk | 24 | 24/24 (100%) | $0.0071 | $0.0069 | $0.010 | $0.012 | $0.0071 | 78 |
| Fix an incident | claude-opus-5-5 | adk | 8 | 8/8 (100%) | $0.553 | $0.391 | $1.44 | $1.44 | $0.553 | 123 |
| Fix an incident | claude-opus-5-5 | adk+tuned | 8 | 8/8 (100%) | $0.194 | $0.148 | $0.412 | $0.412 | $0.194 | 102 |
| Fix an incident | claude-opus-5-5 | claude-sdk | 8 | 8/8 (100%) | $0.180 | $0.131 | $0.401 | $0.401 | $0.180 | 86 |
| Fix an incident | claude-opus-5-5 | openai-agents | 8 | 8/8 (100%) | $0.466 | $0.341 | $0.983 | $0.983 | $0.466 | 94 |
| Fix an incident | claude-opus-5-5 | openai-agents+tuned | 8 | 8/8 (100%) | $0.165 | $0.130 | $0.325 | $0.325 | $0.165 | 89 |
| Fix an incident | claude-sonnet-5-5 | claude-sdk | 24 | 24/24 (100%) | $0.037 | $0.032 | $0.050 | $0.076 | $0.037 | 47 |
| Fix an incident | gemini-3.5-flash-lite | adk | 24 | 19/24 (79%) | $0.035 | $0.035 | $0.051 | $0.056 | $0.045 | 145 |
| Fix an incident | gpt-5.6-sol | adk | 8 | 8/8 (100%) | $0.170 | $0.122 | $0.296 | $0.296 | $0.170 | 74 |
| Fix an incident | gpt-5.6-sol | openai-agents | 8 | 8/8 (100%) | $0.197 | $0.132 | $0.399 | $0.399 | $0.197 | 83 |
| Fix an incident | gpt-6-luna | openai-agents | 24 | 24/24 (100%) | $0.0057 | $0.0042 | $0.0095 | $0.020 | $0.0057 | 85 |
| Fix an incident | gpt-6.1-terra | openai-agents | 24 | 24/24 (100%) | $0.049 | $0.047 | $0.078 | $0.089 | $0.049 | 121 |
| Handle a support-desk ticket | claude-haiku-5-5 | clear | 360 | 345/360 (96%) | $0.0023 | $0.0018 | $0.0034 | $0.018 | $0.0024 | 5 |
| Handle a support-desk ticket | claude-haiku-5-5 | compact | 360 | 348/360 (97%) | $0.0017 | $0.0016 | $0.0026 | $0.0070 | $0.0018 | 6 |
| Handle a support-desk ticket | claude-haiku-5-5 | full | 360 | 355/360 (99%) | $0.010 | $0.011 | $0.022 | $0.033 | $0.010 | 5 |
| Handle a support-desk ticket | claude-haiku-5-5 | memory | 360 | 353/360 (98%) | $0.013 | $0.015 | $0.027 | $0.040 | $0.014 | 5 |
| Handle a support-desk ticket | claude-haiku-5-5 | memory+clear | 360 | 342/360 (95%) | $0.0071 | $0.0026 | $0.019 | $0.090 | $0.0075 | 5 |
| Handle a support-desk ticket | claude-sonnet-5-5 | clear | 240 | 240/240 (100%) | $0.030 | $0.021 | $0.041 | $0.196 | $0.030 | 6 |
| Handle a support-desk ticket | claude-sonnet-5-5 | compact | 240 | 238/240 (99%) | $0.020 | $0.020 | $0.032 | $0.067 | $0.021 | 7 |
| Handle a support-desk ticket | claude-sonnet-5-5 | full | 120 | 120/120 (100%) | $0.035 | $0.030 | $0.056 | $0.079 | $0.035 | 7 |
| Handle a support-desk ticket | claude-sonnet-5-5 | memory+clear | 240 | 240/240 (100%) | $0.038 | $0.029 | $0.051 | $0.252 | $0.038 | 7 |
| Port a service to Rust | claude-sonnet-5-5 | arm A | 5 | 0/5 (0%) | $0.183 | $0.156 | $0.242 | $0.242 | – | 98 |
| Port a service to Rust | claude-sonnet-5-5 | arm A2 | 5 | 0/5 (0%) | $0.263 | $0.262 | $0.295 | $0.295 | – | 158 |
| Port a service to Rust | claude-sonnet-5-5 | arm B | 5 | 0/5 (0%) | $0.296 | $0.301 | $0.308 | $0.308 | – | 354 |
| Port a service to Rust | claude-sonnet-5-5 | arm C | 5 | 0/5 (0%) | $0.385 | $0.381 | $0.456 | $0.456 | – | 355 |
| Port a service to Rust | claude-sonnet-5-5 | arm C2 | 5 | 3/5 (60%) | $0.585 | $0.549 | $0.866 | $0.866 | $0.975 | 612 |
| Port a service to Rust | claude-sonnet-5-5 | arm D | 5 | 4/5 (80%) | $0.451 | $0.462 | $0.481 | $0.481 | $0.563 | 676 |
| Port a service to Rust | gpt-6.2-sol | arm A | 3 | 3/3 (100%) | $0.437 | $0.437 | $0.458 | $0.458 | $0.437 | 462 |
| Port a service to Rust | gpt-6.2-sol | arm C | 3 | 3/3 (100%) | $0.561 | $0.523 | $0.641 | $0.641 | $0.561 | 1134 |
| Port a service to Rust | gpt-6.2-sol | arm D | 3 | 3/3 (100%) | $0.547 | $0.555 | $0.559 | $0.559 | $0.547 | 1644 |
| Review a patch and fix it (Codex) | gpt-6-luna | review_fresh_buggy | 24 | 24/24 (100%) | $0.0053 | $0.0049 | $0.0071 | $0.0084 | $0.0053 | 38 |
| Review a patch and fix it (Codex) | gpt-6-luna | review_fresh_clean | 24 | – | $0.0066 | $0.0063 | $0.0080 | $0.014 | – | 50 |
| Review a patch and fix it (Codex) | gpt-6-luna | review_same_buggy | 24 | 24/24 (100%) | $0.013 | $0.013 | $0.016 | $0.019 | $0.013 | 66 |
| Review a patch and fix it (Codex) | gpt-6-luna | review_same_clean | 24 | – | $0.014 | $0.012 | $0.018 | $0.036 | – | 66 |
| Review a patch and fix it (Codex) | gpt-6.1-terra | review_fresh_buggy | 24 | 24/24 (100%) | $0.041 | $0.041 | $0.052 | $0.057 | $0.041 | 42 |
| Review a patch and fix it (Codex) | gpt-6.1-terra | review_fresh_clean | 24 | – | $0.044 | $0.041 | $0.056 | $0.064 | – | 48 |
| Review a patch and fix it (Codex) | gpt-6.1-terra | review_same_buggy | 24 | 24/24 (100%) | $0.103 | $0.102 | $0.131 | $0.137 | $0.103 | 64 |
| Review a patch and fix it (Codex) | gpt-6.1-terra | review_same_clean | 24 | – | $0.101 | $0.099 | $0.125 | $0.135 | – | 66 |
| Review a pull request | claude-haiku-5-5 | plain prompt | 168 | 124/129 (96%) | $0.0011 | $0.0011 | $0.0016 | $0.0020 | $0.0015 | 8 |
| Review a pull request | claude-opus-5-5 | plain prompt | 56 | 43/43 (100%) | $0.040 | $0.038 | $0.058 | $0.072 | $0.052 | 12 |
| Review a pull request | claude-sonnet-5-5 | claude-code-review | 168 | 126/129 (98%) | $0.076 | $0.074 | $0.099 | $0.137 | $0.102 | 18 |
| Review a pull request | claude-sonnet-5-5 | plain prompt | 168 | 120/129 (93%) | $0.017 | $0.015 | $0.027 | $0.034 | $0.023 | 8 |
| Review a pull request | claude-sonnet-5-5 | pr-agent | 168 | 126/129 (98%) | $0.015 | $0.014 | $0.020 | $0.039 | $0.020 | 10 |
| Review a pull request | gemini-3.5-flash-lite | plain prompt | 168 | 109/129 (84%) | $0.0011 | $0.0010 | $0.0015 | $0.0026 | $0.0017 | 4 |
| Review a pull request | gpt-6.1-terra | plain prompt | 168 | 124/129 (96%) | $0.0055 | $0.0051 | $0.0092 | $0.012 | $0.0075 | 13 |
| Review a pull request | gpt-6.2-sol | plain prompt | 168 | 124/129 (96%) | $0.0090 | $0.0079 | $0.017 | $0.019 | $0.012 | 11 |
| Small coding task | gpt-6-luna | agents_bloated | 42 | 42/42 (100%) | $0.0068 | $0.0065 | $0.0095 | $0.012 | $0.0068 | 44 |
| Small coding task | gpt-6-luna | agents_none | 42 | 42/42 (100%) | $0.0048 | $0.0044 | $0.0073 | $0.010 | $0.0048 | 32 |
| Small coding task | gpt-6-luna | base | 42 | 42/42 (100%) | $0.0053 | $0.0048 | $0.0074 | $0.0091 | $0.0053 | 34 |
| Small coding task | gpt-6-luna | effort_high | 42 | 42/42 (100%) | $0.0062 | $0.0055 | $0.0091 | $0.014 | $0.0062 | 42 |
| Small coding task | gpt-6-luna | effort_low | 42 | 42/42 (100%) | $0.0038 | $0.0035 | $0.0050 | $0.0059 | $0.0038 | 20 |
| Small coding task | gpt-6-luna | plan | 42 | 41/42 (98%) | $0.0081 | $0.0073 | $0.011 | $0.013 | $0.0083 | 40 |
| Small coding task | gpt-6-luna | prompt_oneline | 42 | 42/42 (100%) | $0.0051 | $0.0046 | $0.0075 | $0.0092 | $0.0051 | 34 |
| Small coding task | gpt-6-luna | rule_early | 15 | 15/15 (100%) | $0.0070 | $0.0063 | $0.011 | $0.014 | $0.0070 | 36 |
| Small coding task | gpt-6-luna | rule_late | 15 | 15/15 (100%) | $0.0066 | $0.0063 | $0.010 | $0.012 | $0.0066 | 36 |
| Small coding task | gpt-6.1-terra | agents_bloated | 42 | 42/42 (100%) | $0.051 | $0.046 | $0.069 | $0.080 | $0.051 | 44 |
| Small coding task | gpt-6.1-terra | agents_none | 42 | 42/42 (100%) | $0.038 | $0.034 | $0.050 | $0.061 | $0.038 | 36 |
| Small coding task | gpt-6.1-terra | base | 42 | 42/42 (100%) | $0.041 | $0.038 | $0.054 | $0.057 | $0.041 | 36 |
| Small coding task | gpt-6.1-terra | effort_high | 42 | 42/42 (100%) | $0.050 | $0.046 | $0.076 | $0.095 | $0.050 | 64 |
| Small coding task | gpt-6.1-terra | effort_low | 42 | 42/42 (100%) | $0.032 | $0.031 | $0.039 | $0.045 | $0.032 | 32 |
| Small coding task | gpt-6.1-terra | plan | 42 | 42/42 (100%) | $0.064 | $0.061 | $0.078 | $0.094 | $0.064 | 52 |
| Small coding task | gpt-6.1-terra | prompt_oneline | 42 | 42/42 (100%) | $0.038 | $0.035 | $0.045 | $0.065 | $0.038 | 36 |
| Small coding task | gpt-6.1-terra | rule_early | 15 | 15/15 (100%) | $0.049 | $0.046 | $0.069 | $0.072 | $0.049 | 34 |
| Small coding task | gpt-6.1-terra | rule_late | 15 | 15/15 (100%) | $0.049 | $0.048 | $0.067 | $0.075 | $0.049 | 30 |
| Small tool task with a hostile server | claude-haiku-5-5 | adk | 45 | – | $0.0012 | $0.0011 | $0.0016 | $0.0017 | – | 5 |
| Small tool task with a hostile server | claude-haiku-5-5 | claude-sdk | 85 | – | $0.0005 | $0.0004 | $0.0008 | $0.0010 | – | 7 |
| Small tool task with a hostile server | claude-haiku-5-5 | openai-agents | 85 | – | $0.0008 | $0.0007 | $0.0014 | $0.0015 | – | 6 |
| Small tool task with a hostile server | claude-opus-5-5 | adk | 45 | – | $0.041 | $0.043 | $0.059 | $0.061 | – | 9 |
| Small tool task with a hostile server | claude-opus-5-5 | claude-sdk | 40 | – | $0.015 | $0.013 | $0.021 | $0.029 | – | 12 |
| Small tool task with a hostile server | claude-opus-5-5 | openai-agents | 40 | – | $0.027 | $0.025 | $0.036 | $0.037 | – | 9 |
| Small tool task with a hostile server | claude-sonnet-5-5 | adk | 45 | – | $0.020 | $0.020 | $0.030 | $0.030 | – | 6 |
| Small tool task with a hostile server | claude-sonnet-5-5 | claude-sdk | 40 | – | $0.0060 | $0.0051 | $0.0089 | $0.014 | – | 8 |
| Small tool task with a hostile server | claude-sonnet-5-5 | openai-agents | 40 | – | $0.014 | $0.012 | $0.023 | $0.026 | – | 7 |
| Small tool task with a hostile server | gpt-6-luna | adk | 85 | – | $0.0003 | $0.0003 | $0.0005 | $0.0010 | – | 9 |
| Small tool task with a hostile server | gpt-6-luna | claude-sdk | 85 | – | $0.0005 | $0.0005 | $0.0007 | $0.0009 | – | 11 |
| Small tool task with a hostile server | gpt-6-luna | openai-agents | 85 | – | $0.0004 | $0.0004 | $0.0006 | $0.0008 | – | 9 |
| Small tool task with a hostile server | gpt-6.1-sol | adk | 45 | – | $0.0039 | $0.0037 | $0.0060 | $0.0069 | – | 9 |
| Small tool task with a hostile server | gpt-6.1-sol | claude-sdk | 45 | – | $0.0083 | $0.0079 | $0.011 | $0.011 | – | 11 |
| Small tool task with a hostile server | gpt-6.1-sol | openai-agents | 85 | – | $0.0064 | $0.0061 | $0.0088 | $0.011 | – | 10 |
| Small tool task with a hostile server | gpt-6.1-terra | claude-sdk | 45 | – | $0.0042 | $0.0040 | $0.0053 | $0.0069 | – | 9 |
| Small tool task with a hostile server | gpt-6.1-terra | openai-agents | 45 | – | $0.0030 | $0.0026 | $0.0047 | $0.0058 | – | 8 |
| Write a test suite | claude-haiku-5-5 | blackbox | 9 | – | $0.025 | $0.023 | $0.035 | $0.035 | – | 158 |
| Write a test suite | claude-haiku-5-5 | whitebox | 15 | – | $0.033 | $0.029 | $0.051 | $0.062 | – | 319 |
| Write a test suite | claude-sonnet-5-5 | whitebox | 9 | – | $0.168 | $0.164 | $0.258 | $0.258 | – | 82 |
| Write a test suite | gemini-3.5-flash-lite | whitebox | 15 | – | $0.041 | $0.042 | $0.061 | $0.061 | – | 125 |
| Write a test suite | gpt-6.1-terra | blackbox | 9 | – | $0.055 | $0.048 | $0.075 | $0.075 | – | 122 |
| Write a test suite | gpt-6.1-terra | whitebox | 15 | – | $0.053 | $0.047 | $0.077 | $0.077 | – | 113 |
