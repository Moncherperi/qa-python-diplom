APPROVED_CARD = '4444 4444 4444 4441'
DECLINED_CARD = '4444 4444 4444 4442'

VALID_MONTH = '11'
VALID_YEAR = '27'
VALID_OWNER = 'IVAN IVANOV'
VALID_CVC = '333'

INVALID_CARDS = [
    '4444 4444 4444 444',
    '0000 0000 0000 0000',
    'abcd !@#$ %^&* ()_+'
]

INVALID_MONTHS = ['00', '13', 'abcd !@#$ %^&* ()_+']
INVALID_YEARS = ['25', '50', '1']
INVALID_OWNERS = ['ИВАН ИВАНОВ', '12345', 'abcd !@#$ %^&* ()_+', '!', 'A' * 250]
INVALID_CVCS = ['33', 'abcd !@#$ %^&* ()_+']