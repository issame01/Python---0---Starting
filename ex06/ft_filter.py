def ft_filter(function, iterable):
    """Return a list of items that satisfy the given function."""
    if function is None:
        return [item for item in iterable if item]
    return [item for item in iterable if function(item)]
