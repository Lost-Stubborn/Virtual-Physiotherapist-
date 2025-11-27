# # exercise_manager.py
# import pkgutil
# import importlib
# import inspect
# from base_exercise import BaseExercise
# import exercises  # package

# EXERCISE_REGISTRY = {}

# def load_exercises():
#     """
#     Dynamically import modules under exercises/ and register subclasses of BaseExercise.
#     """
#     global EXERCISE_REGISTRY
#     EXERCISE_REGISTRY = {}
#     pkg_path = exercises.__path__  # package path
#     for finder, name, ispkg in pkgutil.iter_modules(pkg_path):
#         # skip __pycache__ etc.
#         module_name = f"exercises.{name}"
#         try:
#             module = importlib.import_module(module_name)
#         except Exception as e:
#             # fail gracefully if an exercise module has an import error
#             print(f"Failed to import {module_name}: {e}")
#             continue

#         # find classes subclassing BaseExercise
#         for _, obj in inspect.getmembers(module, inspect.isclass):
#             if issubclass(obj, BaseExercise) and obj is not BaseExercise:
#                 # register using display_name if provided else class name
#                 label = getattr(obj, "display_name", obj.__name__)
#                 EXERCISE_REGISTRY[label] = obj

# # public API
# def get_exercise_list():
#     if not EXERCISE_REGISTRY:
#         load_exercises()
#     return list(EXERCISE_REGISTRY.keys())

# def create_exercise(name: str):
#     if not EXERCISE_REGISTRY:
#         load_exercises()
#     cls = EXERCISE_REGISTRY.get(name)
#     if cls:
#         return cls()
#     raise KeyError(f"Exercise '{name}' not found")

import pkgutil
import importlib
import inspect
from base_exercise import BaseExercise
import exercises  # package

EXERCISE_REGISTRY = {}

def load_exercises():
    global EXERCISE_REGISTRY
    EXERCISE_REGISTRY = {}
    pkg_path = exercises.__path__
    for finder, name, ispkg in pkgutil.iter_modules(pkg_path):
        module_name = f"exercises.{name}"
        try:
            module = importlib.import_module(module_name)
        except Exception as e:
            print(f"Failed to import {module_name}: {e}")
            continue

        for _, obj in inspect.getmembers(module, inspect.isclass):
            if issubclass(obj, BaseExercise) and obj is not BaseExercise:
                label = getattr(obj, "display_name", obj.__name__)
                EXERCISE_REGISTRY[label] = obj

def get_exercise_list():
    if not EXERCISE_REGISTRY:
        load_exercises()
    return list(EXERCISE_REGISTRY.keys())

def create_exercise(name: str):
    if not EXERCISE_REGISTRY:
        load_exercises()
    return EXERCISE_REGISTRY[name]()
