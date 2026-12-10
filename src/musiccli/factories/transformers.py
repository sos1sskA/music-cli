def create_genre_filter(genre: str):
    '''
    Замыкание: выбирает треки нужного жанра
    '''
    def genre_filter(tracks):
        return [t for t in tracks if t["genre"] == genre]
    return genre_filter

def create_duration_filter(max_seconds: int):
    '''
    Замыкание: выбирает треки не более
    максимального кол-ва секунд
    '''
    def duration_filter(tracks):
        return [t for t in tracks if t["duration"] <= max_seconds]
    return duration_filter

def create_bpm_filter(min_bpm: int, max_bpm: int):
    '''
    Замыкание: выбирает треки в нужном диапазоне бпм
    '''
    def bpm_filter(tracks):
        return [t for t in tracks if min_bpm <= t["bpm"] <= max_bpm]
    return bpm_filter

def create_pipeline(filters):
    '''
    Замыкание: прогоняет треки последовательно
    через все фильтры
    '''
    def pipeline(tracks):
        for f in filters:
            tracks = f(tracks)
        return "\n".join(
            f'{t["title"]} | {t["genre"]} | {t["duration"]} с | {t["bpm"]} BPM'
            for t in tracks
        )
    return pipeline
