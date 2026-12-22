# POD Toolkit
Native C++17 read-only chunk inspector. It does not yet link OpenXRay or decode ALife entities.
Manual Windows x64 build from a Visual Studio 2022 developer prompt:
```powershell
cmake -S toolkit -B build/toolkit -G "Visual Studio 17 2022" -A x64
cmake --build build/toolkit --config Release
build/toolkit/Release/pod-spawn.exe "path/to/all.spawn"
```
Next integrate the pinned OpenXRay xrCore codec and server entity serializers after verifying their build targets and initialization requirements. Do not edit spawn graphs until round-trip compatibility is tested.
No automated build is configured.
