#include <avr/io.h>
#define F_CPU 16000000UL
#include <util/delay.h>
void init_uart1()
{
	UCSR1B = 0x18;
	UCSR1C = 0x06;
	UBRR1H = 0;
	UBRR1L = 103;
}
void putchar1(char c)
{
	while(!(UCSR1A & (1<<UDRE1)));
	UDR1 = c;
}
char getchar1()
{
	while(!(UCSR1A & (1<<RXC1)));
	return(UDR1);
}

int main()
{
	char c;
	init_uart1();
	DDRA = 0xff;
	while(1)
	{
		c = getchar1();
		putchar1(c);
		PORTA = c;
	}
}
