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

Install and verify a local distribution in Modeler before you start services or run local behaviors.

## Run a script or test case

Choose a k.Actors script or test case available as a file, or use the URN of a behavior already synchronized with the local Resources service. Substitute your own file names and URNs in these commands.

```sh
klab run --file "my script.kactor"
klab test --file "my tests.kactor"
klab run --urn my.project.script
klab test --urn my.project.tests
```

Both commands use local Resources and Runtime services. They reuse a running stack and start the installed distribution if any primary local service needs to come up. Set `--startup-timeout` to change the wait for services and `--timeout` to change the wait for execution. The defaults are 120 and 300 seconds respectively.

Script console output is printed as it arrives. Test runs print a summary and return a nonzero shell exit status if assertions fail or the test report is incomplete. In one-shot mode, exit status `0` means success, `1` means an execution or service failure, and `2` means invalid syntax or arguments. [Choose a k.LAB language](../reference/languages/index.md)

## Work in a scope interactively

Use `scope create NAME` or `scope connect URL` to select a digital twin. Use `scope list` to list the contexts visible on the selected Runtime. Once inside a twin, `scope focus OBSERVATION_ID` selects an observation, `scope up` moves to its parent scope and `scope reset` returns you to the user scope. Type `?` to check the selected twin, focus and observer. With a live agent in the selected scope, `scope send TYPE TEXT` sends a custom message.

Use `state set NAME VALUE` and `state get NAME` to keep values for the current shell. `state set --prompt NAME` asks for input interactively. Use `exit` or Ctrl+D to leave. [Understand scopes](../reference/scopes.md) · [Work in a digital twin](../digital-twins/index.md)

## Find diagnostics

The CLI writes authentication and library diagnostics to `logs/cli.log` in the k.LAB data directory. Command results, script output and command errors remain visible in the terminal.

```sh
klab log
klab log --level WARN --lines 20 --follow
klab log --local runtime --level ERROR
klab log --remote SERVICE_ID --follow
```

`log` shows the last 50 client log lines by default. `--level` sets the minimum severity, and `--follow` shows new entries until Ctrl+C. For service logs, select a service type or use the service ID shown by `?` to distinguish instances of the same type. The service must be reachable and your account must be authorized for its administrative log API. Health and severity use ANSI colors in capable terminals. Set `NO_COLOR` for plain text.
