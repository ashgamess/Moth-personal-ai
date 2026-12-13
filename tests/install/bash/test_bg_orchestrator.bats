#!/usr/bin/env bats

setup() {
    TEST_TMPDIR=$(mktemp -d)
    export MOTH_HOME="$TEST_TMPDIR/.openjarvis"
    mkdir -p "$MOTH_HOME/.state/models"
    mkdir -p "$MOTH_HOME/.scripts"
    # Provide mock scripts that all return success and write the expected state files.
    cat > "$MOTH_HOME/.scripts/install-rust.sh" <<EOF
#!/usr/bin/env bash
exit 0
EOF
    cat > "$MOTH_HOME/.scripts/build-extension.sh" <<EOF
#!/usr/bin/env bash
touch "\$MOTH_HOME/.state/extension-built"
exit 0
EOF
    cat > "$MOTH_HOME/.scripts/pull-model.sh" <<EOF
#!/usr/bin/env bash
key=\$(printf '%s' "\$1" | (command -v sha256sum >/dev/null && sha256sum || shasum -a 256) | cut -d ' ' -f 1)
mkdir -p "\$MOTH_HOME/.state/models/v1"
printf '%s\\n' "\$1" > "\$MOTH_HOME/.state/models/v1/\${key}.ready"
exit 0
EOF
    chmod +x "$MOTH_HOME/.scripts/"*.sh
    export SCRIPT="$BATS_TEST_DIRNAME/../../../scripts/install/bg-orchestrator.sh"
}

model_marker() {
    local model_id="$1" state="$2" key
    key=$(printf '%s' "$model_id" | (command -v sha256sum >/dev/null && sha256sum || shasum -a 256) | cut -d ' ' -f 1)
    printf '%s/.state/models/v1/%s.%s' "$MOTH_HOME" "$key" "$state"
}

teardown() {
    [[ -n "${TEST_TMPDIR:-}" ]] && rm -rf "$TEST_TMPDIR"
}

@test "writes pid file" {
    run bash "$SCRIPT" qwen3.5:9b
    [ "$status" -eq 0 ]
    # bg-orchestrator's pid file is removed by the trap on exit.
    # We verify the file existed at SOME point by checking for the log mention.
    [ -f "$MOTH_HOME/.state/bg-orchestrator.log" ]
    grep -q "pid=" "$MOTH_HOME/.state/bg-orchestrator.log"
}

@test "invokes build-extension after install-rust succeeds" {
    run bash "$SCRIPT" qwen3.5:9b
    [ "$status" -eq 0 ]
    [ -f "$MOTH_HOME/.state/extension-built" ]
}

@test "invokes pull-model.sh for each model arg" {
    run bash "$SCRIPT" qwen3.5:9b qwen3.5:27b
    [ "$status" -eq 0 ]
    [ -f "$(model_marker qwen3.5:9b ready)" ]
    [ -f "$(model_marker qwen3.5:27b ready)" ]
}

@test "removes pid file when done (via trap)" {
    run bash "$SCRIPT" qwen3.5:9b
    [ "$status" -eq 0 ]
    [ ! -f "$MOTH_HOME/.state/bg.pid" ]
}
