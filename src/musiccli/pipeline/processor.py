class MusicPipeline:
    '''
    Класс-конвейер, который последовательно применяет фильтры
    и выводит промежуточный результат
    '''
    def __init__(self, filters):
        '''Создаёт список из фильтров'''
        self._filters = list(filters)

    def process(self, tracks):
        '''Последовательно применяет фильтры на все треки'''
        for f in self._filters:
            tracks = f(tracks)
            print(f"[{f.__name__}] -> {[t['title'] for t in tracks]}")
        return tracks

    def __len__(self):
        '''Выводит кол-во применённых фильтров'''
        return len(self._filters)

    def __iter__(self):
        '''Выводит промежуточный результат'''
        return iter(self._filters)
