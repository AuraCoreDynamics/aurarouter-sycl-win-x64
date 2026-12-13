"""Backend metadata for AuraRouter."""

METADATA = {
    "package_name": "aurarouter-sycl-win-x64",
    "flavor": "Intel SYCL (win-x64)",
    "compute_type": "GPU (Intel)",
    "llama_cpp_build": "b13171",
    "is_gpu": True,
}


def get_info():
    return METADATA

