class CipherXError(Exception): pass
class ValidationError(CipherXError): pass
class UnsupportedFormatError(CipherXError): pass
class DecryptionError(CipherXError): pass
class AuthenticationError(DecryptionError): pass
class FileOperationError(CipherXError): pass
