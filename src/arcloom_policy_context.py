from dataclasses import replace
from typing import Callable, Optional, cast

from arcloom.contracts import Context, Feedback
from arcloom.plugins import Plugin, PluginContext
from arcloom.services import Extension


SERVICE = "policy.search@1"
PolicySearch = Callable[[str], Optional[str]]
EVIDENCE_PREFIX = "Policy reference: "


def setup_context(ctx: PluginContext) -> None:
    search = cast(PolicySearch, ctx.require(SERVICE))

    def add_policy(context: Context) -> Context:
        evidence = search(context.task.request)
        if evidence is None:
            return context
        reference = Feedback(EVIDENCE_PREFIX + evidence)
        return replace(context, history=context.history + (reference,))

    ctx.add_extension(Extension("policy-context@1", before_model=add_policy))


context_consumer = Plugin(
    name="policy-context", version="1.0.0", requires=(SERVICE,), setup=setup_context,
)
