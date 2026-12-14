# Command line

Use `klab` to check your setup from a terminal, run a k.Actors script or test case, and inspect diagnostics. The k.LAB Modeler installer includes the launcher. If your shell cannot find it, run it from the application directory or add that directory to your `PATH`.

Run `klab` by itself to open the interactive shell. Type `help` to list commands and press Tab to complete command names and options. In your operating system shell, pass a command to run it once and return to the shell. Use `klab help run` or `klab run --help` for details on a particular command.

## Sign in and check the stack

The CLI tries the installed certificate when it starts an engine. Check the current identity with `klab auth who`. If you have downloaded a certificate from the Hub, stop any local services and wait for them to shut down before installing it or switching identities. Use `klab auth install "/path/to/klab.cert"` to install it, `klab auth list` to list saved identities, and `klab auth use USERNAME` to switch.

For an anonymous invocation, put `--skip-auth` before the command. For example, `klab --skip-auth services status` checks the standard local endpoints. `klab auth login` explicitly requests certificate authentication.

| Command | What it shows or changes |
| --- | --- |
| `klab "?"` | Show the identity, registered sessions and twins, current scope and observation focus, and last known health of local and remote services. In the interactive shell, type `?`. |
| `klab services status` | Check the local Resources, Reasoner, Resolver and Runtime endpoints. |
| `klab services start` | Start the selected local distribution and wait for the service endpoints to become operational. |
| `klab services stop` | Stop the local stack, including services started by an earlier CLI invocation. Auxiliary shutdown follows the engine setting. |

Install and verify a local distribution before you start services or run local behaviors. You can do this with the [stack commands](#manage-distributions) or in Modeler.

## Manage distributions

Run `klab stack list` to see the builds available to this installation. The list identifies installed builds, builds in the published catalog, and builds compiled from a local source checkout. It marks the selected local build with `(selected)`. Add `--local` to show locally available builds or `--remote` to show published builds. Copy a `VERSION/RELEASE/BUILD` tag from the list and use it in place of `TAG` below.

| Command | What it does |
| --- | --- |
| `klab stack use TAG` | Save a locally available build for future service starts, including those triggered by scripts and tests. |
| `klab stack verify TAG` | Check an installed build against its file manifest. |
| `klab stack verify --remote TAG` | Stream the files for the published build and verify their sizes and hashes without installing them. |
| `klab stack sync TAG` | Install or repair the published distribution containing the specified build. `synchronize` is an alias for `sync`. |
| `klab stack delete TAG` | Remove the specified binary build from the local cache. If it is still published, you can download it again. |

Stop local stack services before switching builds, synchronizing, or deleting a build. Synchronization applies the configured retention policy and can remove older installed builds. Manage source builds in the source checkout. The published catalog is read-only and removing a published build requires the release publisher's tools.

Use `klab stack --help` to check which stack commands your installed CLI supports.

## Open a service dashboard

Run `klab reasoner`, `klab resources`, `klab runtime`, or `klab resolver` to open that service type's web dashboard in your default browser. The CLI prefers an available local service and uses a remote service when it is the only one available. If there are several available remote services, the CLI lists their names. Use `klab runtime list` to see available Runtime services, then select an advertised name with `klab runtime -id "Research Runtime"`. On a headless machine the CLI prints the dashboard URL.

## Run a script or test case

Choose a k.Actors script or test case available as a file, or use the URN of a behavior already synchronized with the local Resources service. Substitute your own file names and URNs in these commands.

```sh
klab run --file "my script.kactor"
klab test --file "my tests.kactor"
klab run --urn my.project.script
klab test --urn my.project.tests
```

Both commands use local Resources and Runtime services. They reuse a ready local stack. If local services need to start, the CLI starts them from the selected build and prints `Starting local k.LAB services...` to standard error. Set `--startup-timeout` to change the wait for services and `--timeout` to change the wait for execution. The startup wait defaults to 120 seconds. Scripts and tests have no execution timeout unless you supply one.

Script console output is printed as it arrives. Test runs print a summary and return a nonzero shell exit status if assertions fail or the test report is incomplete. In one-shot mode, exit status `0` means success, `1` means an execution or service failure, and `2` means invalid syntax or arguments. [Choose a k.LAB language](../reference/languages/index.md)

## Work in a scope interactively

Use `scope deploy SOURCE` to initialize a saved project as a working twin. [Deploy a project for a decision](../digital-twins/project-deployment.md) shows the required extent and dependency options. Use `scope create NAME` to start an exploratory context or `scope connect URL` to reopen a deployed twin. Use `scope list` to list the contexts visible on the selected Runtime. Once inside a twin, `scope focus OBSERVATION_ID` selects an observation, `scope up` moves to its parent scope and `scope reset` returns you to the user scope. Type `?` to check the selected twin, focus and observer. With a live agent in the selected scope, `scope send TYPE TEXT` sends a custom message.

Use `state set NAME VALUE` and `state get NAME` to keep values for the current shell. `state set --prompt NAME` asks for input interactively. Use `exit` or Ctrl+D to leave. [Understand scopes](../reference/scopes.md) · [Work in a digital twin](../digital-twins/index.md)

## Find diagnostics

The CLI writes authentication and library diagnostics to `logs/cli.log` in the k.LAB data directory. Command results, script output and command errors remain visible in the terminal.

```sh
klab log
klab log --level WARN --lines 20 --follow
klab log --local runtime --level ERROR
klab log --remote SERVICE_NAME --follow
```

`log` shows the last 50 client log lines by default. `--level` sets the minimum severity, and `--follow` shows new entries until Ctrl+C. For service logs, select a service type or use the advertised service name shown by `?` to distinguish instances of the same type. The service must be reachable and your account must be authorized for its administrative log API. Health and severity use ANSI colors in capable terminals. Set `NO_COLOR` for plain text.
