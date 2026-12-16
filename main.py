from pathlib import Path
from datetime import datetime
import json
import sys

from src.musiccli.factories.transformers import create_genre_filter, create_duration_filter
from src.musiccli.analyzers.analyzer import Playlist
from src.musiccli.pipeline.processor import MusicPipeline
from src.musiccli import __version__

import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="Обработка плейлиста")
    parser.add_argument("-i", "--input", required=True, help="Путь ко входному файлу")
    parser.add_argument("-o", "--output", default="data/output.txt", help="Путь к выходному файлу")
    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze"],
        default="process",
        help="Режим работы: process или analyze"
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод")
    parser.add_argument("--genre-filter", type=str, help="Фильтр треков по жанру")
    parser.add_argument("--duration-filter", type=int, help="Фильтр треков по длительности")
    return parser.parse_args()

def main():

    args = parse_args()
    path_in = Path(args.input)
    path_out = Path(args.output)
    path_log = Path("data/app.log")

    path_log.parent.mkdir(parents=True, exist_ok=True)
    def write_log(level, code, message):
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(path_log, "a", encoding="utf-8") as f:
            f.write(f"[{time}] [{level}] [{code}] {message}\n")

    write_log("INFO", 0, f"Программа запущена в версии {__version__}")

    def load_data(path):
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        if not text.strip():
            write_log("WARNING", 0, f"Файл {path} пустой")
            return []
        tracks = json.loads(text)
        if not isinstance(tracks, list):
            raise ValueError
        if len(tracks) == 0:
            write_log("WARNING", 0, f"Файл {path} пустой")
        else:
            write_log("INFO", 0, f"Файл {path} успешно открыт")
        return tracks

    try:
        tracks = load_data(path_in)
    except FileNotFoundError:
        write_log("ERROR", 1, f"Файл {path_in} не существует")
        sys.exit(1)
    except IsADirectoryError:
        write_log("ERROR", 1, f"Путь {path_in} ведёт к папке, а не к файлу")
        sys.exit(1)
    except json.JSONDecodeError:
        write_log("ERROR", 3, f"Неверный формат файла .json: {path_in}")
        sys.exit(3)
    except PermissionError:
        write_log("ERROR", 1, f"Нет прав на чтение файла {path_in}")
        sys.exit(1)
    except OSError as e:
        write_log("ERROR", 1, f"Файл {path_in}: {e}")
        sys.exit(1)
    except ValueError:
        write_log("ERROR", 3, f"Неверный формат файла .json: {path_in}")
        sys.exit(3)

    def save_data(path, result):
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, "a", encoding="utf-8") as f:
                f.write(result)
            write_log("INFO", 0, f"Файл {path} успешно обновлён")
        except PermissionError:
            write_log("ERROR", 2, f"Нет прав на запись в файл {path}")
            sys.exit(2)
        except IsADirectoryError:
            write_log("ERROR", 1, f"Путь {path} ведёт к папке, а не к файлу")
            sys.exit(1)
        except OSError as e:
            write_log("ERROR", 1, f"Файл {path}: {e}")
            sys.exit(1)

    if args.verbose:
        print(f"Загружено треков: {len(tracks)}")

    filters = []
    if args.genre_filter:
        filters.append(create_genre_filter(args.genre_filter))
    if args.duration_filter is not None:
        filters.append(create_duration_filter(args.duration_filter))
    if len(filters) == 0:
        write_log("WARNING", 0, f"В конвейер 'filters' не добавлен ни один фильтр")
    if args.mode == "process":

        pipeline = MusicPipeline(filters)
        tracks_result = pipeline.process(tracks)
        lines = "\n".join(
            f'{t["title"]} | {t["genre"]} | {t["duration"]} с | {t["bpm"]} BPM'
            for t in tracks_result
        )
        result = 'Обновлённый плейлист:\n\n' + lines + '\n\n'
        save_data(path_out, result)

    elif args.mode == "analyze":

        playlist = Playlist(tracks)
        for f in filters:
            playlist(f)
        result = 'Обновлённый плейлист:\n' + '\n' + str(playlist) + 2*'\n' + 'История изменений:\n' + '\n' + ", ".join(playlist.history()) + '\n'
        save_data(path_out, result)


if __name__ == "__main__":
    main()
