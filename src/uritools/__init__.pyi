import ipaddress
from collections.abc import Iterable, Mapping, Sequence
from typing import Any, AnyStr, Generic, NamedTuple, TypeAlias, overload

__all__ = (
    "GEN_DELIMS",
    "RESERVED",
    "SUB_DELIMS",
    "UNRESERVED",
    "isabspath",
    "isabsuri",
    "isnetpath",
    "isrelpath",
    "issamedoc",
    "isuri",
    "uricompose",
    "uridecode",
    "uridefrag",
    "uriencode",
    "urijoin",
    "urisplit",
    "uriunsplit",
)
__version__: str

GEN_DELIMS: str
SUB_DELIMS: str
RESERVED: str
UNRESERVED: str

@overload
def uriencode(
    uristring: str,
    safe: str | bytes = "",
    encoding: str = "utf-8",
    errors: str = "strict",
) -> bytes: ...
@overload
def uriencode(
    uristring: bytes,
    safe: str | bytes = "",
    encoding: str | None = "utf-8",
    errors: str = "strict",
) -> bytes: ...
@overload
def uridecode(
    uristring: str | bytes,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str: ...
@overload
def uridecode(
    uristring: str | bytes,
    encoding: None,
    errors: str = "strict",
) -> bytes: ...

class DefragResult(NamedTuple, Generic[AnyStr]):
    uri: AnyStr
    fragment: AnyStr | None
    def geturi(self) -> AnyStr: ...
    @overload
    def getfragment(
        self,
        default: None = None,
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> str | None: ...
    @overload
    def getfragment(
        self,
        default: str,
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> str: ...
    @overload
    def getfragment(
        self,
        default: None = None,
        *,
        encoding: None,
        errors: str = "strict",
    ) -> bytes | None: ...
    @overload
    def getfragment(
        self,
        default: None,
        encoding: None,
        errors: str = "strict",
    ) -> bytes | None: ...
    @overload
    def getfragment(
        self,
        default: bytes,
        encoding: None,
        errors: str = "strict",
    ) -> bytes: ...

class SplitResult(NamedTuple, Generic[AnyStr]):
    scheme: AnyStr | None
    authority: AnyStr | None
    path: AnyStr
    query: AnyStr | None
    fragment: AnyStr | None
    @property
    def userinfo(self) -> AnyStr | None: ...
    @property
    def host(self) -> AnyStr | None: ...
    @property
    def port(self) -> AnyStr | None: ...
    def geturi(self) -> AnyStr: ...
    @overload
    def getscheme(self, default: None = None) -> str | None: ...
    @overload
    def getscheme(self, default: str) -> str: ...
    @overload
    def getauthority(
        self,
        default: tuple[Any, Any, Any] | list[Any] | None = None,
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> tuple[
        str | None,
        str | ipaddress.IPv4Address | ipaddress.IPv6Address | None,
        int | None,
    ]: ...
    @overload
    def getauthority(
        self,
        default: tuple[Any, Any, Any] | list[Any] | None = None,
        *,
        encoding: None,
        errors: str = "strict",
    ) -> tuple[
        bytes | None,
        str | ipaddress.IPv4Address | ipaddress.IPv6Address | None,
        int | None,
    ]: ...
    @overload
    def getauthority(
        self,
        default: tuple[Any, Any, Any] | list[Any] | None,
        encoding: None,
        errors: str = "strict",
    ) -> tuple[
        bytes | None,
        str | ipaddress.IPv4Address | ipaddress.IPv6Address | None,
        int | None,
    ]: ...
    @overload
    def getuserinfo(
        self,
        default: None = None,
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> str | None: ...
    @overload
    def getuserinfo(
        self,
        default: str,
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> str: ...
    @overload
    def getuserinfo(
        self,
        default: None = None,
        *,
        encoding: None,
        errors: str = "strict",
    ) -> bytes | None: ...
    @overload
    def getuserinfo(
        self,
        default: None,
        encoding: None,
        errors: str = "strict",
    ) -> bytes | None: ...
    @overload
    def getuserinfo(
        self,
        default: bytes,
        encoding: None,
        errors: str = "strict",
    ) -> bytes: ...
    @overload
    def gethost(
        self,
        default: None = None,
        errors: str = "strict",
    ) -> str | ipaddress.IPv4Address | ipaddress.IPv6Address | None: ...
    @overload
    def gethost(
        self,
        default: str | ipaddress.IPv4Address | ipaddress.IPv6Address,
        errors: str = "strict",
    ) -> str | ipaddress.IPv4Address | ipaddress.IPv6Address: ...
    @overload
    def getport(self, default: None = None) -> int | None: ...
    @overload
    def getport(self, default: int) -> int: ...
    @overload
    def getpath(self, encoding: str = "utf-8", errors: str = "strict") -> str: ...
    @overload
    def getpath(self, encoding: None, errors: str = "strict") -> bytes: ...
    @overload
    def getquery(
        self,
        default: None = None,
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> str | None: ...
    @overload
    def getquery(
        self,
        default: str,
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> str: ...
    @overload
    def getquery(
        self,
        default: None = None,
        *,
        encoding: None,
        errors: str = "strict",
    ) -> bytes | None: ...
    @overload
    def getquery(
        self,
        default: None,
        encoding: None,
        errors: str = "strict",
    ) -> bytes | None: ...
    @overload
    def getquery(
        self,
        default: bytes,
        encoding: None,
        errors: str = "strict",
    ) -> bytes: ...
    @overload
    def getquerydict(
        self,
        sep: str | bytes = "&",
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> dict[str, list[str | None]]: ...
    @overload
    def getquerydict(
        self,
        sep: str | bytes = "&",
        *,
        encoding: None,
        errors: str = "strict",
    ) -> dict[bytes, list[bytes | None]]: ...
    @overload
    def getquerydict(
        self,
        sep: str | bytes,
        encoding: None,
        errors: str = "strict",
    ) -> dict[bytes, list[bytes | None]]: ...
    @overload
    def getquerylist(
        self,
        sep: str | bytes = "&",
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> list[tuple[str, str | None]]: ...
    @overload
    def getquerylist(
        self,
        sep: str | bytes = "&",
        *,
        encoding: None,
        errors: str = "strict",
    ) -> list[tuple[bytes, bytes | None]]: ...
    @overload
    def getquerylist(
        self,
        sep: str | bytes,
        encoding: None,
        errors: str = "strict",
    ) -> list[tuple[bytes, bytes | None]]: ...
    @overload
    def getfragment(
        self,
        default: None = None,
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> str | None: ...
    @overload
    def getfragment(
        self,
        default: str,
        encoding: str = "utf-8",
        errors: str = "strict",
    ) -> str: ...
    @overload
    def getfragment(
        self,
        default: None = None,
        *,
        encoding: None,
        errors: str = "strict",
    ) -> bytes | None: ...
    @overload
    def getfragment(
        self,
        default: None,
        encoding: None,
        errors: str = "strict",
    ) -> bytes | None: ...
    @overload
    def getfragment(
        self,
        default: bytes,
        encoding: None,
        errors: str = "strict",
    ) -> bytes: ...
    def isuri(self) -> bool: ...
    def isabsuri(self) -> bool: ...
    def isnetpath(self) -> bool: ...
    def isabspath(self) -> bool: ...
    def isrelpath(self) -> bool: ...
    def issamedoc(self) -> bool: ...
    def transform(self, ref: AnyStr, strict: bool = False) -> SplitResult[AnyStr]: ...

def uridefrag(uristring: AnyStr) -> DefragResult[AnyStr]: ...
def urisplit(uristring: AnyStr) -> SplitResult[AnyStr]: ...
def uriunsplit(parts: Iterable[AnyStr | None]) -> AnyStr: ...
@overload
def urijoin(base: str, ref: str | bytes, strict: bool = False) -> str: ...
@overload
def urijoin(base: bytes, ref: str, strict: bool = False) -> str: ...
@overload
def urijoin(base: bytes, ref: bytes, strict: bool = False) -> bytes: ...
def isuri(uristring: str | bytes) -> bool: ...
def isabsuri(uristring: str | bytes) -> bool: ...
def isnetpath(uristring: str | bytes) -> bool: ...
def isabspath(uristring: str | bytes) -> bool: ...
def isrelpath(uristring: str | bytes) -> bool: ...
def issamedoc(uristring: str | bytes) -> bool: ...

_QueryType: TypeAlias = (
    str
    | bytes
    | Mapping[str, object]
    | Mapping[bytes, object]
    | Mapping[str | bytes, object]
    | Iterable[tuple[str | bytes, object]]
)

def uricompose(
    scheme: str | bytes | None = None,
    authority: str
    | bytes
    | Sequence[str | bytes | ipaddress.IPv4Address | ipaddress.IPv6Address | int | None]
    | None = None,
    path: str | bytes = "",
    query: _QueryType | None = None,
    fragment: str | bytes | None = None,
    userinfo: str | bytes | None = None,
    host: str | bytes | ipaddress.IPv4Address | ipaddress.IPv6Address | None = None,
    port: int | str | bytes | None = None,
    querysep: str = "&",
    encoding: str = "utf-8",
) -> str: ...
