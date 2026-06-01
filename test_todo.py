import unittest
import os
import tempfile
from task import HighPriorityTask, LowPriorityTask, NormalTask, Task
from task_factory import TaskFactory
from file_handler import FileHandler
from task_manager import TaskManager


class TestTask(unittest.TestCase):
    def test_high_priority_task_creation(self):
        task = HighPriorityTask("Test")
        self.assertEqual(task.title, "Test")
        self.assertEqual(task.deadline, "")
        self.assertFalse(task.done)
        self.assertEqual(task.priority_label(), "HIGH")

    def test_low_priority_task_creation(self):
        task = LowPriorityTask("Buy milk")
        self.assertEqual(task.priority_label(), "LOW")
        self.assertEqual(task.color_code(), "\033[92m")

    def test_normal_task_creation(self):
        task = NormalTask("Walk dog")
        self.assertEqual(task.priority_label(), "NORMAL")
        self.assertEqual(task.color_code(), "")

    def test_mark_done(self):
        task = NormalTask("Test")
        self.assertFalse(task.done)
        task.mark_done()
        self.assertTrue(task.done)

    def test_mark_undone(self):
        task = NormalTask("Test")
        task.mark_done()
        task.mark_undone()
        self.assertFalse(task.done)

    def test_title_setter_empty_raises(self):
        task = NormalTask("Test")
        with self.assertRaises(ValueError):
            task.title = "   "

    def test_cannot_instantiate_abstract(self):
        with self.assertRaises(TypeError):
            Task("Test")

    def test_to_dict(self):
        task = HighPriorityTask("X", "Y")
        d = task.to_dict()
        self.assertEqual(d["type"], "HighPriorityTask")
        self.assertEqual(d["title"], "X")
        self.assertFalse(task.done)


class TestTaskFactory(unittest.TestCase):
    def test_create_high_priority(self):
        task = TaskFactory.create_task("H", "Title")
        self.assertIsInstance(task, HighPriorityTask)

    def test_create_low_priority(self):
        task = TaskFactory.create_task("L", "Title")
        self.assertIsInstance(task, LowPriorityTask)

    def test_create_normal_priority(self):
        task = TaskFactory.create_task("N", "Title")
        self.assertIsInstance(task, NormalTask)

    def test_invalid_priority_raises(self):
        with self.assertRaises(ValueError):
            TaskFactory.create_task("X", "Title")

    def test_from_dict_restores_done_state(self):
        data = {
            "type": "HighPriorityTask",
            "title": "X",
            "description": "Y",
            "done": "True",
            "created_at": "2026-01-01T00:00:00",
        }
        task = TaskFactory.from_dict(data)
        self.assertTrue(task.done)


class TestFileHandler(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        self.tmp.close()
        self.handler = FileHandler(self.tmp.name)

    def tearDown(self):
        if os.path.exists(self.tmp.name):
            os.remove(self.tmp.name)

    def test_save_and_load(self):
        tasks = [
            HighPriorityTask("Urgent"),
            LowPriorityTask("Later"),
            NormalTask("Whenever"),
        ]
        tasks[1].mark_done()
        self.handler.save(tasks)

        loaded = self.handler.load()
        self.assertEqual(len(loaded), 3)
        self.assertEqual(loaded[0].title, "Urgent")
        self.assertTrue(loaded[1].done)
        self.assertIsInstance(loaded[0], HighPriorityTask)

    def test_load_nonexistent_returns_empty(self):
        handler = FileHandler("nonexistent_file_123.csv")
        self.assertEqual(handler.load(), [])


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        TaskManager.reset_instance()
        self.tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        self.tmp.close()
        self.manager = TaskManager(FileHandler(self.tmp.name))

    def tearDown(self):
        if os.path.exists(self.tmp.name):
            os.remove(self.tmp.name)
        TaskManager.reset_instance()

    def test_singleton_returns_same_instance(self):
        m1 = TaskManager()
        m2 = TaskManager()
        self.assertIs(m1, m2)

    def test_add_and_count_tasks(self):
        self.assertEqual(len(self.manager), 0)
        
        task = NormalTask("Testuoti koda")
        self.manager.add_task(task)
        
        self.assertEqual(len(self.manager), 1)
        self.assertEqual(self.manager.tasks[0].title, "Testuoti koda")

    def test_add_invalid_raises(self):
        with self.assertRaises(TypeError):
            self.manager.add_task("not a task")

    def test_mark_task_as_done(self):
        task = NormalTask("Ginti kursini")
        self.manager.add_task(task)
        
        self.assertFalse(self.manager.tasks[0].done)
        self.manager.mark_done(0)
        self.assertTrue(self.manager.tasks[0].done)

    def test_remove_task(self):
        task = NormalTask("Ishiukshlinti")
        self.manager.add_task(task)
        
        self.assertEqual(len(self.manager), 1)
        self.manager.remove_task(0)
        self.assertEqual(len(self.manager), 0)

    def test_invalid_index_errors(self):
        with self.assertRaises(IndexError):
            self.manager.mark_done(999)
            
        with self.assertRaises(IndexError):
            self.manager.remove_task(999)

    def test_save_and_load_roundtrip(self):
        self.manager.add_task(HighPriorityTask("A"))
        self.manager.add_task(LowPriorityTask("B"))
        self.manager.save()
        self.manager.clear()
        self.assertEqual(len(self.manager), 0)
        self.manager.load()
        self.assertEqual(len(self.manager), 2)


if __name__ == "__main__":
    unittest.main()