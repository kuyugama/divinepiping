import typing
import operator


@typing.final
class MetaOperator:
    def __init__(self, pipeline: "Pipeline"):
        self.__pipeline__ = pipeline

    @property
    def prev(self):
        prev = self.__pipeline__.__prev__
        if prev is None:
            raise ValueError("No previous object")

        return MetaOperator(prev)

    def into(
        self,
        func: typing.Callable[..., typing.Any],
        *args: typing.Any,
        **kwargs: typing.Any,
    ):
        value = func(self.__pipeline__.__value__, *args, **kwargs)

        return MetaOperator(
            Pipeline(
                value,
                self.__pipeline__,
            )
        )

    def note(
        self,
        func: typing.Callable[..., typing.Any],
        *args: typing.Any,
        **kwargs: typing.Any,
    ):
        func(self.__pipeline__.__value__, *args, **kwargs)
        return self

    @property
    def value(self):
        return self.__pipeline__.__value__

    @property
    def _(self):
        return self.__pipeline__

    @property
    def log(self):
        print("Value:", self.value)
        return self

    def eq(self, other: typing.Any):
        return self.into(operator.eq, other)

    def gt(self, other: typing.Any):
        return self.into(operator.gt, other)

    def ge(self, other: typing.Any):
        return self.into(operator.ge, other)

    def lt(self, other: typing.Any):
        return self.into(operator.lt, other)

    def le(self, other: typing.Any):
        return self.into(operator.le, other)

    def add(self, other: typing.Any):
        return self.into(operator.add, other)

    def sub(self, other: typing.Any):
        return self.into(operator.sub, other)

    def mul(self, other: typing.Any):
        return self.into(operator.mul, other)

    def truediv(self, other: typing.Any):
        return self.into(operator.truediv, other)

    def floordiv(self, other: typing.Any):
        return self.into(operator.floordiv, other)

    def is_(self, other: typing.Any):
        return self.into(operator.is_, other)

    def is_not(self, other: typing.Any):
        return self.into(operator.is_not, other)

    def contains(self, other: typing.Any):
        return self.into(operator.contains, other)

    def xor(self, other: typing.Any):
        return self.into(operator.xor, other)

    def or_(self, other: typing.Any):
        return self.into(operator.or_, other)

    def and_(self, other: typing.Any):
        return self.into(operator.and_, other)

    @property
    def neg(self):
        return self.into(operator.neg)

    @property
    def not_(self):
        return self.into(operator.not_)


class Pipeline:
    def __init__(self, value: typing.Any, prev: "Pipeline | None" = None):
        self.__prev__: Pipeline | None = prev
        self.__value__: typing.Any = value

    @property
    def _(self):
        return MetaOperator(self)

    def __getattr__(self, name: str) -> typing.Any:
        attr = getattr(self.__value__, name)

        if callable(attr):

            def call(*args: typing.Any, **kwargs: typing.Any):
                return Pipeline(attr(*args, **kwargs), prev=self)

            return call

        return Pipeline(attr, self)
