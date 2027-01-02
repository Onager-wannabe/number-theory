"""Immutable matrices over the integers."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True, init=False)
class IntegerMatrix:
    """An immutable matrix with exact integer entries."""

    entries: tuple[tuple[int, ...], ...]
    _ncols: int

    def __init__(
        self,
        rows: Iterable[Iterable[int]],
        ncols: int | None = None,
    ) -> None:
        if ncols is not None:
            if isinstance(ncols, bool) or not isinstance(ncols, int):
                raise TypeError("Column count must be an integer.")
            if ncols < 0:
                raise ValueError("Column count must be non-negative.")
        if isinstance(rows, (str, bytes)):
            raise TypeError("Matrix rows must be an iterable of rows.")

        try:
            raw_rows = tuple(rows)
        except TypeError as error:
            raise TypeError("Matrix rows must be iterable.") from error

        normalised: list[tuple[int, ...]] = []
        expected_width: int | None = None

        for row in raw_rows:
            if isinstance(row, (str, bytes)):
                raise TypeError("Each matrix row must be an iterable of integers.")

            try:
                values = tuple(row)
            except TypeError as error:
                raise TypeError("Each matrix row must be iterable.") from error

            if expected_width is None:
                expected_width = len(values)
            elif len(values) != expected_width:
                raise ValueError("All matrix rows must have the same length.")

            for value in values:
                if isinstance(value, bool) or not isinstance(value, int):
                    raise TypeError("Matrix entries must be integers.")

            normalised.append(values)

        if expected_width is not None and ncols is not None:
            if expected_width != ncols:
                raise ValueError("Column count does not match the rows.")

        actual_ncols = expected_width if expected_width is not None else ncols or 0
        object.__setattr__(self, "entries", tuple(normalised))
        object.__setattr__(self, "_ncols", actual_ncols)

    @property
    def nrows(self) -> int:
        """Return the number of rows."""
        return len(self.entries)

    @property
    def ncols(self) -> int:
        """Return the number of columns."""
        return self._ncols

    @property
    def shape(self) -> tuple[int, int]:
        """Return the matrix dimensions."""
        return self.nrows, self.ncols

    @property
    def T(self) -> IntegerMatrix:
        """Return the transpose."""
        return IntegerMatrix(
            tuple(
                tuple(self.entries[row][column] for row in range(self.nrows))
                for column in range(self.ncols)
            ),
            ncols=self.nrows,
        )

    def __getitem__(self, index: int) -> tuple[int, ...]:
        return self.entries[index]
