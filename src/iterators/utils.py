from dataclasses import dataclass, field
from itertools import batched
from typing import Iterable, TypeAlias

SomeRemoteData: TypeAlias = int


@dataclass
class Query:
    per_page: int = 3
    page: int = 1


@dataclass
class Page:
    per_page: int = 3
    results: Iterable[SomeRemoteData] = field(default_factory=list)
    next: int | None = None

def request(query: Query) -> Page:
    data = [i for i in range(0, 10)]
    chunks = list(batched(data, query.per_page))
    return Page(
        per_page=query.per_page,
        results=chunks[query.page - 1],
        next=query.page + 1 if query.page < len(chunks) else None,
    )


class RetrieveRemoteData:
    def __init__(self, per_page):
        self.per_page = per_page

    def __iter__(self):
        query = Query(per_page=self.per_page, page=1)
        while True:
            chunk = request(query)
            for i in chunk.results:
                yield i
            if chunk.next is None:
                break
            query = Query(per_page=self.per_page, page=chunk.next)


class Fibo:
    def __init__(self, n):
        self.n = n
        self.count = 0
        self.first_num = 0
        self.second_num = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.count < self.n:
            self.count += 1
            result = self.first_num
            self.first_num, self.second_num = self.second_num, self.first_num + self.second_num
        else:
            raise StopIteration
        return result

print(list(Fibo(10)))
