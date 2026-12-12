# custom_nodes/my_comfyui_custom_node_to_prevent_websockets_from_dying_on_idle.py

import aiohttp.web

_orig_init = aiohttp.web.WebSocketResponse.__init__

def _patched_init(self, *args, **kwargs):
    kwargs.setdefault("heartbeat", 30.0)
    _orig_init(self, *args, **kwargs)

aiohttp.web.WebSocketResponse.__init__ = _patched_init

NODE_CLASS_MAPPINGS = {}
