class GraphException(Exception):
    """Raised when graph is not valid."""
    pass

class DimNEQFileException(GraphException):
    """Raised when dimensions of graph do not match those specified in file."""
    pass

class NoHorseException(GraphException):
    """Raised when graph does not contain a horse."""
    pass

class PreEnclosedException(GraphException):
    """Raised when horse is cannot escape even when no walls are placed."""
    pass

class PortalCountException(GraphException):
    """Raised when there are not exactly 2P portals."""
    pass




class SolnException(Exception):
    """Raised when solution is not valid."""
    pass

class ExitException(SolnException):
    """Raised when horse can reach the exit."""
    pass

class WallCountException(SolnException):
    """Raised when more walls are used than allowed."""
    pass

class BadWallException(SolnException):
    """Raised when a wall is placed on an invalid tile."""
    pass
