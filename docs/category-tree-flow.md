graph TD

    Client --> CategoryAPI

    CategoryAPI --> CategoryService

    CategoryService --> CacheCheck{Redis Cache?}

    CacheCheck -- Hit --> ReturnCache

    CacheCheck -- Miss --> BuildTree

    BuildTree --> DFS[Recursive DFS]

    DFS --> SaveCache

    SaveCache --> ReturnTree