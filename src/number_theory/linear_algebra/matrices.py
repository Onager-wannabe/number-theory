"""Immutable matrices over the rational numbers."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True, slots=True, init=False)
class RationalMatrix:
    """An immutable matrix with exact rational entries."""

    entries: tuple[tuple[Fraction, ...], ...]
    _ncols: int

    def __init__(
        self,
        rows: Iterable[Iterable[int | Fraction]],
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

        normalised: list[tuple[Fraction, ...]] = []
        expected_width: int | None = None

        for row in raw_rows:
            if isinstance(row, (str, bytes)):
                raise TypeError("Each matrix row must be an iterable of numbers.")

            try:
                values = tuple(row)
            except TypeError as error:
                raise TypeError("Each matrix row must be iterable.") from error

            if expected_width is None:
                expected_width = len(values)
            elif len(values) != expected_width:
                raise ValueError("All matrix rows must have the same length.")

            converted = []
            for value in values:
                if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
                    raise TypeError("Matrix entries must be integers or Fractions.")
                converted.append(Fraction(value))

            normalised.append(tuple(converted))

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
    def T(self) -> RationalMatrix:
        """Return the transpose."""
        return RationalMatrix(
            tuple(
                tuple(self.entries[row][column] for row in range(self.nrows))
                for column in range(self.ncols)
            ),
            ncols=self.nrows,
        )

    def __getitem__(self, index: int) -> tuple[Fraction, ...]:
        return self.entries[index]

    def __add__(self, other: RationalMatrix) -> RationalMatrix:
        if not isinstance(other, RationalMatrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("Matrix addition requires equal dimensions.")

        return RationalMatrix(
            tuple(
                tuple(
                    self.entries[i][j] + other.entries[i][j] for j in range(self.ncols)
                )
                for i in range(self.nrows)
            ),
            ncols=self.ncols,
        )

    def __sub__(self, other: RationalMatrix) -> RationalMatrix:
        if not isinstance(other, RationalMatrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("Matrix subtraction requires equal dimensions.")

        return RationalMatrix(
            tuple(
                tuple(
                    self.entries[i][j] - other.entries[i][j] for j in range(self.ncols)
                )
                for i in range(self.nrows)
            ),
            ncols=self.ncols,
        )

    def __matmul__(self, other: RationalMatrix) -> RationalMatrix:
        if not isinstance(other, RationalMatrix):
            return NotImplemented
        if self.ncols != other.nrows:
            raise ValueError(
                "Matrix multiplication requires matching inner dimensions."
            )

        return RationalMatrix(
            tuple(
                tuple(
                    sum(
                        (
                            self.entries[i][k] * other.entries[k][j]
                            for k in range(self.ncols)
                        ),
                        Fraction(0),
                    )
                    for j in range(other.ncols)
                )
                for i in range(self.nrows)
            ),
            ncols=other.ncols,
        )


def matrix_identity(size: int) -> RationalMatrix:
    """Return the identity matrix of the given non-negative size."""
    if isinstance(size, bool) or not isinstance(size, int):
        raise TypeError("Identity matrix size must be an integer.")
    if size < 0:
        raise ValueError("Identity matrix size must be non-negative.")

    return RationalMatrix(
        tuple(tuple(Fraction(int(i == j)) for j in range(size)) for i in range(size))
    )
