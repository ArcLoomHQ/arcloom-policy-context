import unittest

from arcloom import Plugin, Profile
from arcloom.contracts import Decision, Reply, Task
from arcloom_policy_context import SERVICE, context_consumer


class Preview:
    name = "preview"

    def decide(self, context):
        return Decision(Reply(context.history[-1].message))


class PolicyContextTests(unittest.TestCase):
    def test_adds_reference_only_to_model_context(self):
        def setup(ctx):
            ctx.provide(SERVICE, lambda query: "[policy#1] Example")

        provider = Plugin("source", "1", setup, provides=(SERVICE,))
        profile = Profile("policy", Preview(), (), plugins=(context_consumer, provider))
        result = profile.build().run(Task("id", "returns"))
        self.assertIn("[policy#1]", result.answer)
        self.assertEqual(result.state.history, ())

    def test_missing_provider_is_reported(self):
        with self.assertRaisesRegex(ValueError, "policy.search@1"):
            Profile("policy", Preview(), (), plugins=(context_consumer,)).build()
