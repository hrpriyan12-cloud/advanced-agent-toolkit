import unittest
from agent_toolkit import Registry, Memory, evaluate

class ToolkitTests(unittest.TestCase):
    def test_approval(self):
        registry = Registry()
        registry.register("double", lambda x: x * 2)
        with self.assertRaises(PermissionError):
            registry.invoke("double", {"x": 3})
        self.assertEqual(registry.invoke("double", {"x": 3}, approved=True), 6)

    def test_unknown_tool(self):
        with self.assertRaises(KeyError):
            Registry().invoke("unknown", {})

    def test_memory(self):
        memory = Memory()
        memory.remember("key", [1])
        memory.recall("key").append(2)
        self.assertEqual(memory.recall("key"), [1])
        memory.forget("key")
        with self.assertRaises(KeyError):
            memory.recall("key")

    def test_evaluation(self):
        self.assertEqual(evaluate([(2, 4), (3, 5)], lambda x: x * 2),
                         [{"passed": True}, {"passed": False}])

if __name__ == "__main__":
    unittest.main()
