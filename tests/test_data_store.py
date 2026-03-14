from services.data_store import DataStore


def test_data_store_creates_default_state(tmp_path):
    store = DataStore(file_path=str(tmp_path / "state.json"))
    state = store.load()

    assert "rider" in state
    assert "program" in state
    assert len(state["service_history"]) >= 1


def test_add_service_request_persists(tmp_path):
    store = DataStore(file_path=str(tmp_path / "state.json"))
    store.load()
    store.add_service_request("2026-03-14", "Brake check", "Rear brake squeak")

    state = store.load()
    assert any("Requested: Brake check" == x["service_type"] for x in state["service_history"])
