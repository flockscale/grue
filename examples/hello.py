import grue

grue.init(address="127.0.0.1:50061")  # any node of the cluster


@grue.remote(cpus=1, memory_mb=256)
def square(x):
    return x * x


print(grue.get([square.remote(i) for i in range(10)]))
