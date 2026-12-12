#include <avr/io.h>
#define F_CPU 16000000UL
#include <util/delay.h>
void putchar0(char c)
{
	while(!(UCSR0A & 0x20));
	UDR0 = c;
}
int main()
{
	int i;
	char data[]="HI\n\r";
	UBRR0H = 0;
	UBRR0L = 8;

	UCSR0B = 0x08;
	UCSR0C = 0x06;
	while(1)
	{
		i=0;
		while(data[i]!= '\0')
			putchar0(data[i++]);
		_delay_ms(1000);
	}
}
