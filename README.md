# Bingham Cyclery Mobile App

A **mobile-first, Python-powered app** for Android and iOS built with [Kivy](https://kivy.org/) + [KivyMD](https://kivymd.readthedocs.io/).

This repository includes a Phase 1 implementation for:

1. User Accounts & Profiles
2. Employer eBike Program Hub
3. Service & Maintenance
4. Education & Safety
5. Communication & Notifications
6. Tracking Data / Incentives

## Why Python + Kivy

- Single Python codebase for Android + iOS.
- Mobile UI toolkit with touch support.
- Works well for MVPs and internal enterprise apps.

## Project Structure

- `main.py` — app entry point and screen orchestration
- `services/data_store.py` — lightweight JSON persistence
- `models.py` — dataclasses for core entities
- `sample_data.py` — seed data for first-run experience
- `ui/` — Kivy UI components

## Local Development

### 1) Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Run the app

```bash
python main.py
```

### 4) See the app display immediately (desktop preview)

After running `python main.py`, a Kivy window opens showing the mobile UI tabs:
- Profile
- Program
- Service
- Safety
- Comms
- Tracking

If the window does not appear:
- confirm you are running in a machine with a GUI/display server
- on Linux, ensure `DISPLAY` is set (for example when using local desktop or X forwarding)

### 5) See it on an Android phone

1. Build debug APK:
   ```bash
   buildozer android debug
   ```
2. Install on a connected device:
   ```bash
   buildozer android deploy run
   ```

### 6) See it on iPhone (macOS only)

1. Build using `kivy-ios` and open the generated Xcode project.
2. Run to simulator or physical iPhone from Xcode.

## Mobile Packaging

### Android (Buildozer)

1. Install Buildozer and Android build dependencies.
2. Generate spec:
   ```bash
   buildozer init
   ```
3. Update `buildozer.spec` with app requirements:
   - `requirements = python3,kivy,kivymd`
4. Build APK:
   ```bash
   buildozer android debug
   ```

### iOS (Kivy-iOS)

1. Use macOS with Xcode.
2. Install kivy-ios and toolchain dependencies.
3. Build and run through Xcode.

## Notes

- This MVP stores data locally in `data/app_state.json`.
- Replace local storage with your backend (e.g., FastAPI + PostgreSQL) in Phase 2.
