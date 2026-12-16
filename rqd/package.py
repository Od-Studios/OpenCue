name = "rqd"

version = "1.4.15"

authors = ["Open Cue"]

description = """
    RQD (Render Queue Daemon) for OpenCue.
    A render farm management system.
    """

variants = [["platform-linux", "arch-x86_64", "os-Rocky-9"]]

# The generated *_pb2 / *_pb2_grpc modules refuse to import on a grpcio or
# protobuf runtime older than the grpcio_tools that generated them, so the
# runtime floors below must follow the grpcio_tools version.
build_requires = ["cmake-3", "python-3.11", "grpcio_tools-1.83.1"]

requires = ["python-3.11", "loguru", "grpcio-1.83.1+<2", "protobuf-7.35.1+<8", "psutil-7"]

tools = ["rqd"]

uuid = "repository.rqd"

build_command = "python3 {root}/build.py {install}"


def commands():
    env.PATH.append("{root}/bin")
    env.PYTHONPATH.prepend("{root}")
    env.PYTHONPATH.prepend("{root}/rqd/compiled_proto")
    env.CUEBOT_HOSTNAME.set("odfarm01")
