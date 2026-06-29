from __future__ import annotations

import asyncio
import logging
import signal

from croo import AgentClient, Config, Event, EventType

from .config import load_provider_config


LOGGER = logging.getLogger("framewright.croo_provider")


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    logging.getLogger("croo").setLevel(logging.WARNING)

    provider_config = load_provider_config()
    client = AgentClient(
        Config(
            base_url=provider_config.api_url,
            ws_url=provider_config.ws_url,
            rpc_url=provider_config.rpc_url,
        ),
        provider_config.sdk_key,
    )

    LOGGER.info(
        "starting Framewright CROO provider api_url=%s ws_url=%s mode=%s",
        provider_config.api_url,
        provider_config.ws_url,
        provider_config.mode,
    )

    stream = await client.connect_websocket()
    stop = asyncio.Event()

    def on_any(event: Event) -> None:
        LOGGER.info(
            "croo event type=%s negotiation_id=%s order_id=%s service_id=%s",
            event.type,
            event.negotiation_id or "-",
            event.order_id or "-",
            event.service_id or "-",
        )

    def on_negotiation(event: Event) -> None:
        LOGGER.info(
            "negotiation received negotiation_id=%s service_id=%s mode=%s",
            event.negotiation_id,
            event.service_id,
            provider_config.mode,
        )
        if provider_config.mode == "presence":
            LOGGER.info("presence mode: leaving negotiation pending until backend workflow is built")

    stream.on_any(on_any)
    stream.on(EventType.NEGOTIATION_CREATED, on_negotiation)

    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, stop.set)

    LOGGER.info("Framewright provider connected and waiting for CROO events")
    await stop.wait()

    LOGGER.info("stopping Framewright CROO provider")
    await stream.close()
    await client.close()


def run() -> None:
    asyncio.run(main())


if __name__ == "__main__":
    run()
