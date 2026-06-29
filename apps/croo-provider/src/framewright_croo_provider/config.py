from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


DEFAULT_CROO_API_URL = "https://api.croo.network"
DEFAULT_CROO_WS_URL = "wss://api.croo.network"


@dataclass(frozen=True)
class ProviderConfig:
    api_url: str
    ws_url: str
    sdk_key: str
    rpc_url: str
    mode: str


def load_provider_config() -> ProviderConfig:
    load_dotenv(".env.local")
    load_dotenv()

    sdk_key = _env("CROO_SDK_KEY") or _env("CROO_API_KEY")
    if not sdk_key:
        raise RuntimeError("Missing CROO_SDK_KEY or CROO_API_KEY in environment.")

    return ProviderConfig(
        api_url=_env("CROO_API_URL") or _env("CROO_API_BASE") or DEFAULT_CROO_API_URL,
        ws_url=_env("CROO_WS_URL") or _derive_ws_url(_env("CROO_API_URL") or _env("CROO_API_BASE")),
        sdk_key=sdk_key,
        rpc_url=_env("BASE_RPC_URL") or "https://mainnet.base.org",
        mode=_env("FRAMEWRIGHT_PROVIDER_MODE") or "presence",
    )


def _env(name: str) -> str:
    return os.getenv(name, "").strip()


def _derive_ws_url(api_url: str) -> str:
    if not api_url:
        return DEFAULT_CROO_WS_URL
    if api_url.startswith("https://"):
        return "wss://" + api_url.removeprefix("https://")
    if api_url.startswith("http://"):
        return "ws://" + api_url.removeprefix("http://")
    return DEFAULT_CROO_WS_URL
