from typing import Union, List


def normalize_path(path: Union[str, List[str]]) -> List[str]:
    """TODO: Implement this function"""
    # Convert string path to list of components
    if isinstance(path, str):
        # Split on both forward slash and backslash to handle different OS path separators
        components = []
        current = ""
        for char in path:
            if char in ['/', '\\']:
                if current:
                    components.append(current)
                    current = ""
            else:
                current += char
        if current:
            components.append(current)
    else:
        components = path[:]  # Make a copy to avoid modifying the original
    
    # Normalize the path components
    normalized = []
    for component in components:
        if component == "" or component == ".":
            # Skip empty components and current directory references
            continue
        elif component == "..":
            # Go up one directory if possible
            if normalized:
                normalized.pop()
        else:
            # Regular directory/file name
            normalized.append(component)
    
    return normalized
