# Grue

Grue is a distributed runtime for Python, implemented in Rust. You write ordinary Python functions, and Grue runs them
across many machines, moves data between them and retries work that fails.

**We plan to open-source Grue.** Until then, this repository holds the documentation, and the compiled programs are free
to use and install with pip.

## Install

```bash
pip install grue==0.1.0 --find-links https://github.com/flockscale/gruesort/releases/expanded_assets/v0.1.0
```

The package contains everything a cluster needs: the Python library you write programs with, and the compiled Rust
programs that run them, `grue control` and `grue node`. It needs Python 3.11 or later, on
Linux (x86-64 or ARM64, glibc 2.17 or later) or macOS 11 or later (Intel or Apple silicon).

## Try it on one machine

A cluster is one **control plane**, which decides where tasks run, and a **node** on every machine, which starts Python
workers to run them, keeps their results in memory and sends them to other nodes.
Start one of each, in two terminals:

```bash
grue control --listen 127.0.0.1:50051
```

```bash
grue node --node-id node-1 --listen 127.0.0.1:50061 --control-addr 127.0.0.1:50051 --cpus 4
```

Then run a program that connects to the node ([`examples/hello.py`](examples/hello.py)):

```python
import grue

grue.init(address="127.0.0.1:50061")  # any node of the cluster


@grue.remote(cpus=1, memory_mb=256)
def square(x):
    return x * x


print(grue.get([square.remote(i) for i in range(10)]))
```

```
[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

## Run it on several machines

Install `grue` on every machine, with the same Python and grue versions. Start the control plane on one of them and a
node on each. Every node joins the cluster by connecting to the control plane:

```bash
grue control --listen <control-ip>:50051
grue node --node-id <unique-name> --listen <this-machine-ip>:50061 --control-addr <control-ip>:50051 --cpus 16
```

A node uses two ports: the one in `--listen`, and that port plus 1000 for moving data. `grue node --help` lists the other
options.

**Use a trusted network only.** Grue has no authentication or encryption yet: anyone who can reach its ports can run
code on your machines.

## Where Grue is going

- **Cross-region jobs with gang scheduling.** Workers that belong together will start together in one region, while the
  rest of the job runs wherever GPUs are available.
- **GPU objects.** Tensors will stay in GPU memory and move directly between GPUs, tracked by the same reference counting
  as every other Grue object.
- **Elastic clusters.** Grue will add machines when work is waiting and remove them when they are idle, so a stable
  trainer can run alongside cheap spot machines that come and go.
- **Topology-aware scheduling.** Grue is meant to know how your machines are connected, from zones and racks down to the
  links between GPUs, and to place work that communicates close together.
- **Kubernetes.** Grue will run seamlessly inside your existing Kubernetes cluster, next to everything else you run there.

## Built with Grue

[GrueSort](https://github.com/flockscale/gruesort) sorts 100 TB on 40 machines, and is our entry to the 2026 CloudSort
benchmark. Its code is open source, with a demo that runs on a laptop.

## License

The package is free to install and run for any purpose, and to share unmodified. See [LICENSE](LICENSE).

Questions and bug reports: please open an issue.
