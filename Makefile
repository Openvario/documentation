SUBDIRS = legacy/ug_openvario legacy/dev_openvario legacy/release_notes
     
.PHONY: pdf $(SUBDIRS)
     
pdf: $(SUBDIRS)
     
$(SUBDIRS):
	$(MAKE) -C $@ pdf