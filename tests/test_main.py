from orca_talkback.__main__ import AUDIO_STALL_SECONDS, check_audio


class StalledSpeaker:
    def __init__(self, seconds):
        self.seconds = seconds

    def stalled_seconds(self):
        return self.seconds


def test_the_daemon_restarts_when_macos_audio_has_deadlocked_playback():
    restarts: list[int] = []
    check_audio(StalledSpeaker(AUDIO_STALL_SECONDS + 1), restart=lambda: restarts.append(1))
    assert restarts == [1]


def test_the_daemon_keeps_running_while_playback_progresses():
    restarts: list[int] = []
    check_audio(StalledSpeaker(0.0), restart=lambda: restarts.append(1))
    check_audio(StalledSpeaker(AUDIO_STALL_SECONDS - 1), restart=lambda: restarts.append(1))
    assert restarts == []
