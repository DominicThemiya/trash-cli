import os


class Describer:
    def __init__(self, fs):
        self.fs = fs

    def describe(self, path):
        """
        Return a textual description of the file pointed by this path.
        Options:
         - "symbolic link"
         - "directory"
         - "'.' directory"
         - "'..' directory"
         - "regular file"
         - "regular empty file"
         - "non existent"
         - "entry"
        """
        if self.fs.is_symlink(path):
            return 'symbolic link'
        elif self.fs.path_isdir(path):
            return self._describe_directory(path)
        elif self.fs.path_isfile(path):
            return self._describe_file(path)
        elif not self.fs.path_exists(path):
            return 'non existent'
        else:
            return 'entry'

    @staticmethod
    def _describe_directory(path):
        if _is_dot_or_dot_dot_itself(path):
            return 'directory'
        elif os.path.basename(path) == '.':
            return "'.' directory"
        elif os.path.basename(path) == '..':
            return "'..' directory"
        else:
            return 'directory'

    def _describe_file(self, path):
        if self.fs.file_size(path) == 0:
            return 'regular empty file'
        else:
            return 'regular file'


def _is_dot_or_dot_dot_itself(path):
    return path in ('.', '..')
