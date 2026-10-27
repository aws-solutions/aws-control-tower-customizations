import os


def is_safe_path(allowed_base_directory: str, target_path: str) -> bool:
    real_allowed_base_directory = os.path.realpath(allowed_base_directory)
    real_target_path = os.path.realpath(target_path)

    try:
        common_path = os.path.commonpath([real_target_path, real_allowed_base_directory])
    except ValueError:
        return False

    return common_path == real_allowed_base_directory
