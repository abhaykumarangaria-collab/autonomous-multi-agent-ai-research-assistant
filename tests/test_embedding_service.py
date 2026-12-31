import numpy as np
import pytest

from research_assistant.services.embedding_service import EmbeddingService


class FakeEmbeddingModel:
    def encode(
        self,
        texts,
        convert_to_numpy,
        normalize_embeddings,
        show_progress_bar,
    ):
        assert convert_to_numpy is True
        assert normalize_embeddings is True
        assert show_progress_bar is False

        return np.ones((len(texts), 384), dtype=np.float32)


def test_embed_texts():
    service = EmbeddingService()
    service.model = FakeEmbeddingModel()

    embeddings = service.embed_texts(
        ["Artificial Intelligence", "Machine Learning"]
    )

    assert embeddings.shape == (2, 384)
    assert embeddings.dtype == np.float32


def test_embed_single_text():
    service = EmbeddingService()
    service.model = FakeEmbeddingModel()

    embeddings = service.embed_texts(["Deep Learning"])

    assert embeddings.shape == (1, 384)


def test_empty_text_list():
    service = EmbeddingService()

    with pytest.raises(ValueError, match="cannot be empty"):
        service.embed_texts([])


def test_reject_blank_text():
    service = EmbeddingService()

    with pytest.raises(ValueError, match="non-empty strings"):
        service.embed_texts(["Valid text", "   "])


def test_model_loads_only_when_needed():
    service = EmbeddingService()

    assert service.model is None