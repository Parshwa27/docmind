from app.services.embeddings import _batched


def test_batched_splits_inputs_by_batch_size() -> None:
    batches = list(_batched(["one", "two", "three"], batch_size=2))

    assert batches == [["one", "two"], ["three"]]
