from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

def _handle_PortStatus(event):
    port = event.ofp.desc.port_no
    reason = event.ofp.reason

    if reason == 0:
        state = "ADDED"
    elif reason == 1:
        state = "DELETED"
    elif reason == 2:
        state = "MODIFIED"
    else:
        state = "UNKNOWN"

    log.info(f"[ALERT] Port {port} changed: {state}")

def launch():
    core.openflow.addListenerByName("PortStatus", _handle_PortStatus)
    log.info("Port Monitor Controller Started")
