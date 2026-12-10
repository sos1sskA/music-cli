class Playlist:
    '''
    Класс, который хранит список треков и применяет
    к ним фильтры
    '''

    def __init__(self, tracks):
        '''
        Создаёт список треков и пустой список истории
        изменений
        '''
        self._tracks = list(tracks)
        self._history = []

    def __call__(self, filter_func):
        '''
        Применяет к трекам фильтры и добавляет
        изменения в историю
        '''
        self._tracks = filter_func(self._tracks)
        self._history.append(filter_func.__name__)
        return self

    def __len__(self):
        '''
        Выводит длину плейлиста
        '''
        return len(self._tracks)

    def __str__(self):
        '''
        Выводит плейлист
        '''
        if not self._tracks:
            return "Плейлист пуст"
        lines = [
            f'{i}. {t["title"]} ({t["genre"]}, {t["duration"]} с, {t["bpm"]} BPM)'
            for i, t in enumerate(self._tracks[:3], start=1)
        ]
        rest = len(self._tracks) - 3
        if rest > 0:
            lines.append(f"... и ещё {rest}")
        return "\n".join(lines)

    def history(self):
        '''
        Выводит историю изменений
        '''
        return list(self._history)
