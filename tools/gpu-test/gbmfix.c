/* Makes the desktop ask the graphics chip for its screen buffers, not the screen driver. */
extern int open(const char *, int, ...); extern void *dlsym(void *, const char *); extern int close(int);
void *gbm_create_device(int fd)
{
	void *(*real)(int) = (void *(*)(int))dlsym((void *)-1L, "gbm_create_device");
	int chip = open("/dev/dri/renderD128", 02000002); /* O_RDWR | O_CLOEXEC */
	if (chip < 0) return real(fd);
	return real(chip);
}
