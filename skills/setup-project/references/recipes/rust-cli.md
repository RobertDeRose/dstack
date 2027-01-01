# Rust CLI recipe

Use this for a compiled command-line application whose dependencies and lifecycle fit Cargo. Preserve an existing Rust
workspace/toolchain when it is already coherent.

## Starting stack

For a greenfield project, prefer:

- Cargo for project creation, dependencies, builds, tests, and locking;
- clap with derive support for a structured CLI;
- rustfmt and Clippy from the Rust toolchain for formatting and linting;
- built-in Cargo tests unless a demonstrated need justifies another runner.

A typical native start is:

```bash
cargo new <project> --bin
cd <project>
cargo add clap --features derive
```

Do not add a framework, task runner, documentation site, or alternate test runner merely because it is common in larger
Rust projects.

## Checks and smoke path

Use project-owned commands equivalent to:

```bash
cargo fmt --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --all-features
```

Adjust features/workspace scope to the actual project instead of blindly preserving those flags. The smoke test should
invoke the built CLI through a supported user-facing command, normally `--help` plus one harmless representative action.

If local Git hooks are useful, keep one existing/repository-owned mechanism that invokes the same checks. Do not add a
second orchestration layer around Cargo.

## Documentation

Start with a README covering installation/build, the first useful command, important configuration, and expected output.
Use rustdoc for code/API reference where it helps maintainers. Add a separate documentation site only when reader needs
justify it; Rust does not imply mdBook.

## Official references

- [Cargo: creating a new package](https://doc.rust-lang.org/cargo/guide/creating-a-new-project.html)
- [The Cargo Book](https://doc.rust-lang.org/cargo/)
- [clap derive tutorial](https://docs.rs/clap/latest/clap/_derive/_tutorial/)
- [rustfmt](https://github.com/rust-lang/rustfmt)
- [Clippy](https://doc.rust-lang.org/clippy/)
