import importlib.util
import json
import os
import shutil
import sys
import tempfile
import types

sdk = types.ModuleType("foundry_local_sdk")
for name in (
    "AudioItem", "AudioSession", "Configuration", "FoundryLocalManager",
    "MessageItem", "Request", "RequestOptions", "SpeechResultItem", "TextItem",
):
    setattr(sdk, name, type(name, (), {}))
sys.modules["foundry_local_sdk"] = sdk

sample = os.path.join(os.path.dirname(__file__), "..", "python", "foundry-local-whisper.py")
spec = importlib.util.spec_from_file_location("whisper_sample", sample)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

with module.audio_chunks(sys.argv[1]) as paths:
    if len(paths) == 1 and paths[0] == sys.argv[1]:
        print("null")
    else:
        directory = tempfile.mkdtemp(prefix="whisper-test-copy-")
        try:
            copies = []
            for path in paths:
                target = os.path.join(directory, os.path.basename(path))
                shutil.copyfile(path, target)
                copies.append(target)
            print(json.dumps(copies))
        except BaseException:
            shutil.rmtree(directory)
            raise
